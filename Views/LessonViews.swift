import SwiftUI

struct LessonListView: View {
    let lessons = ContentRepository.shared.lessons
    @EnvironmentObject var store: StudyStore

    var body: some View {
        ZStack {
            AppBackground()
            ScrollView {
                VStack(spacing: Theme.Space.m) {
                    overallProgress
                    ForEach(ExamDomain.allCases) { domain in
                        let items = lessons.filter { $0.domain == domain }
                        if !items.isEmpty {
                            VStack(alignment: .leading, spacing: Theme.Space.s) {
                                HStack {
                                    DomainChip(domain: domain)
                                    Spacer()
                                    domainProgressLabel(domain, total: items.count)
                                }
                                ForEach(items) { lesson in
                                    NavigationLink { LessonDetailView(lesson: lesson) } label: {
                                        lessonRow(lesson)
                                    }.buttonStyle(.pressable)
                                }
                            }
                        }
                    }
                }
                .padding(Theme.Space.l)
            }
        }
        .navigationTitle("レッスン")
        .navigationBarTitleDisplayMode(.inline)
    }

    // 全体の履修進捗バー
    private var overallProgress: some View {
        let done = store.completedLessonCount
        let total = lessons.count
        let rate = total == 0 ? 0 : Double(done) / Double(total)
        return Card(padding: Theme.Space.m) {
            VStack(alignment: .leading, spacing: Theme.Space.s) {
                HStack {
                    Text("学習の進み具合").font(.system(size: 14, weight: .bold)).foregroundStyle(Theme.navy)
                    Spacer()
                    Text("\(done) / \(total) レッスン").captionStyle()
                }
                ProgressView(value: rate).tint(Theme.orange)
                Text(done == total && total > 0 ? "全レッスン履修おつかれさまでした。"
                                                : "解説を読んで確認問題を解くと、履修済みになります。")
                    .captionStyle()
            }
        }
    }

    private func domainProgressLabel(_ domain: ExamDomain, total: Int) -> some View {
        let done = store.completedLessonCount(in: domain)
        let allDone = done == total && total > 0
        return HStack(spacing: 4) {
            if allDone {
                Image(systemName: "checkmark.seal.fill").font(.system(size: 12)).foregroundStyle(Theme.green)
            }
            Text("\(done)/\(total)")
                .font(.system(size: 12, weight: .semibold))
                .foregroundStyle(allDone ? Theme.green : Theme.inkSoft)
        }
    }

    private func lessonRow(_ lesson: Lesson) -> some View {
        let done = store.isLessonCompleted(lesson.id)
        return Card(padding: Theme.Space.m) {
            HStack(spacing: Theme.Space.m) {
                ZStack(alignment: .bottomTrailing) {
                    Image(systemName: "text.book.closed.fill").foregroundStyle(.white)
                        .frame(width: 40, height: 40).background(lesson.domain.color)
                        .clipShape(RoundedRectangle(cornerRadius: 10))
                    if done {
                        Image(systemName: "checkmark.circle.fill")
                            .font(.system(size: 16))
                            .foregroundStyle(Theme.green)
                            .background(Circle().fill(.white).frame(width: 14, height: 14))
                            .offset(x: 5, y: 5)
                    }
                }
                VStack(alignment: .leading, spacing: 2) {
                    HStack(spacing: 6) {
                        Text(lesson.title)
                            .font(.system(size: 15, weight: .semibold))
                            .foregroundStyle(done ? Theme.inkSoft : Theme.ink)
                        if done {
                            Text("履修済み")
                                .font(.system(size: 10, weight: .bold))
                                .foregroundStyle(Theme.green)
                                .padding(.horizontal, 6).padding(.vertical, 2)
                                .background(Theme.green.opacity(0.12))
                                .clipShape(Capsule())
                        }
                    }
                    Text(questionSummary(lesson)).captionStyle()
                }
                Spacer()
                Image(systemName: "chevron.right").foregroundStyle(Theme.inkSoft).font(.system(size: 13))
            }
        }
    }
}

/// レッスン一覧の補足行（基礎問題があれば併記する）
private func questionSummary(_ lesson: Lesson) -> String {
    let basic = lesson.basicQuizIds?.count ?? 0
    let quiz = patternCountLabel(lesson.quizIds.count)
    let parts = basic > 0 ? "基礎\(patternCountLabel(basic))・確認\(quiz)" : "確認問題\(quiz)"
    return "約\(lesson.estimatedMinutes)分・\(parts)"
}

// MARK: - 問題パターン（基礎・確認を5問ずつのA/B/Cに分ける）

/// 1パターンの問題数
private let patternSize = 5

/// 問題IDを先頭から5問ずつに区切る（15問ならA/B/Cの3パターン）
private func patterns(_ ids: [String]) -> [[String]] {
    stride(from: 0, to: ids.count, by: patternSize).map { Array(ids[$0..<min($0 + patternSize, ids.count)]) }
}

/// 「5問×3」のような表記。5で割り切れないときは総数で出す
private func patternCountLabel(_ count: Int) -> String {
    count > patternSize && count % patternSize == 0 ? "\(patternSize)問×\(count / patternSize)" : "\(count)問"
}

/// レッスン内で選ばれた問題パターン
private struct PracticeSet: Hashable {
    enum Kind: Hashable { case basic, confirm }
    let kind: Kind
    let index: Int
    let ids: [String]
    /// 「読む → 基礎問題 → 次のレッスン」の流れで開いたか
    var flow = false
    /// A, B, C …
    var letter: String { String(UnicodeScalar(UInt8(65 + index))) }
}

struct LessonDetailView: View {
    /// 表示中のレッスン。「次のレッスンへ」で画面を積まずに入れ替える（戻るが深くならない）
    @State private var lesson: Lesson
    @EnvironmentObject var store: StudyStore
    /// 次のレッスンに入ったとき、カード教材をすぐ開く
    @State private var showCards = false

    init(lesson: Lesson) {
        _lesson = State(initialValue: lesson)
    }
    /// 基礎・確認のうち選ばれたパターン（A/B/C）
    @State private var activeSet: PracticeSet?
    @State private var showChallenge = false
    @State private var showDrill = false
    /// ドリルは毎回シャッフルして一定数だけ出題する。タップ時に確定してここへ入れる。
    @State private var drillQuestions: [QuizQuestion] = []
    /// 教材の読み方（サクッと／ふつう／じっくり）。全レッスン共通で覚えておく。
    @AppStorage(LessonMode.storageKey) private var modeRaw = LessonMode.card.rawValue
    /// カードのモードで、下の長文を開いているか
    @State private var showLongText = false
    /// レッスンごとの YouTube 講義動画の対応表
    @ObservedObject private var videos = LectureVideos.shared

    private var mode: LessonMode { LessonMode(rawValue: modeRaw) ?? .card }
    private var cards: LessonCards? {
        guard let c = ContentRepository.shared.cards[lesson.id], !c.units.isEmpty else { return nil }
        return c
    }

    /// 1回のドリルで出題する問題数
    private let drillSessionSize = 10

    private var isDone: Bool { store.isLessonCompleted(lesson.id) }
    /// カリキュラム順で次のレッスン
    private var nextLesson: Lesson? {
        let all = ContentRepository.shared.lessons
        guard let i = all.firstIndex(where: { $0.id == lesson.id }), i + 1 < all.count else { return nil }
        return all[i + 1]
    }
    private var basicIds: [String] { lesson.basicQuizIds ?? [] }
    private var challengeIds: [String] { lesson.challengeQuizIds ?? [] }
    private var drillIds: [String] { lesson.drillQuizIds ?? [] }

    var body: some View {
        ZStack {
            AppBackground()
            ScrollViewReader { proxy in
            ScrollView {
                VStack(alignment: .leading, spacing: Theme.Space.l) {
                    HStack {
                        DomainChip(domain: lesson.domain)
                        Spacer()
                        if isDone {
                            HStack(spacing: 4) {
                                Image(systemName: "checkmark.circle.fill").foregroundStyle(Theme.green)
                                Text("履修済み").font(.system(size: 12, weight: .bold)).foregroundStyle(Theme.green)
                            }
                        } else {
                            Text("約\(lesson.estimatedMinutes)分").captionStyle()
                        }
                    }
                    Text(lesson.title).titleStyle()

                    // 読み方の切り替え（カード教材があるレッスンだけ）
                    if cards != nil {
                        LessonModeSwitch(mode: Binding(get: { mode }, set: { modeRaw = $0.rawValue }))
                    }

                    Card {
                        HStack(alignment: .top, spacing: Theme.Space.s) {
                            Image(systemName: "sparkles").foregroundStyle(Theme.orange)
                            GlossaryText(text: lesson.summary, size: 14, weight: .medium, color: Theme.ink)
                        }
                    }

                    // 講義動画（このレッスンの動画が YouTube にあるときだけ）
                    if let v = videos.video(exam: ExamContext.current.key, lesson: lesson.id), let url = LectureVideos.watchURL(v) {
                        lectureVideoCard(url: url, minutes: v.min)
                    }

                    // 本文：カードのモードなら区切りの一覧＋長文（たたんで置く）、じっくりなら今までの長文
                    if let cards, mode != .long {
                        CardUnitsSection(lesson: lesson, cards: cards, mode: mode, finishStep: finishStep)
                            .id(lesson.id)
                        longTextToggle
                        if showLongText { LessonSectionsView(lesson: lesson, aid: true) }
                    } else {
                        // 本文の節＋出題ポイント（言葉と意味のカード）。マーカー・かくして覚える付き
                        LessonSectionsView(lesson: lesson, aid: true)
                        // 読み終えたら、そのまま基礎問題へ
                        if let finishStep {
                            PrimaryButton(title: finishStep.title, icon: "arrow.right") { finishStep.action() }
                                .accessibilityIdentifier("lessonFinishNext")
                        }
                    }

                    // 基礎問題 → 確認問題 の順に解いてもらう。どちらも5問ずつのパターンA/B/Cから選ぶ
                    if !basicIds.isEmpty || !lesson.quizIds.isEmpty { stepsCard }

                    // ランダム問題（このレッスンの範囲から毎回シャッフルして出題）
                    if !drillIds.isEmpty { drillCard }

                    // 中級チャレンジ（腕試し）
                    if !challengeIds.isEmpty { challengeCard }

                    // 履修済みマークの手動トグル
                    completionButton

                    // 次のレッスンへ（カリキュラム順）。画面を積まずに、この画面の中身を入れ替える
                    if let next = nextLesson {
                        Button {
                            goNextLesson(autoStart: false)
                        } label: {
                            HStack(spacing: Theme.Space.s) {
                                VStack(alignment: .leading, spacing: 2) {
                                    Text("次のレッスン").font(.system(size: 12, weight: .bold)).foregroundStyle(Theme.blue)
                                    Text(next.title).font(.system(size: 15, weight: .semibold)).foregroundStyle(Theme.navy)
                                        .lineLimit(2).fixedSize(horizontal: false, vertical: true)
                                }
                                Spacer(minLength: 0)
                                Image(systemName: "arrow.right").font(.system(size: 14, weight: .bold)).foregroundStyle(Theme.blue)
                            }
                            .padding(Theme.Space.l)
                            .frame(maxWidth: .infinity, minHeight: 56, alignment: .leading)
                            .background(RoundedRectangle(cornerRadius: Theme.Radius.button, style: .continuous)
                                .stroke(Theme.blue.opacity(0.5), lineWidth: 1.5))
                        }
                        .buttonStyle(.pressable)
                    }
                }
                .padding(Theme.Space.l)
                .id("top")
            }
            .onChange(of: lesson.id) {
                withAnimation(.easeOut(duration: 0.25)) { proxy.scrollTo("top", anchor: .top) }
            }
            }
        }
        .navigationTitle("レッスン")
        .navigationBarTitleDisplayMode(.inline)
        .navigationDestination(isPresented: $showCards) {
            if let cards {
                CardUnitView(lesson: lesson, cards: cards,
                             unitIndex: resumeUnit(cards), mode: mode, finishStep: finishStep)
            }
        }
        .navigationDestination(item: $activeSet) { set in
            let questions = set.ids.compactMap { ContentRepository.shared.question(id: $0) }
            let lessonId = lesson.id
            if set.kind == .confirm {
                // 確認問題：解き終えたら「次のレッスン」か「別の確認問題」を選べる。
                // 全パターン解き終えたら「次のレッスン」か「ランダム問題」。
                // 流れで開いた（基礎問題の無いレッスン）か、全パターン解き終えたら履修済みにする
                QuizPlayerView(title: "確認問題\(set.letter)・\(lesson.title)",
                               questions: questions, showLessonLink: false,
                               nextStep: flowNextStep,
                               moreSteps: { confirmMoreSteps(after: set) },
                               onComplete: {
                                   let answered = store.answeredQuestionIds()
                                   if set.flow || lesson.quizIds.allSatisfy(answered.contains) {
                                       store.markLessonCompleted(lessonId)
                                   }
                               })
            } else if set.flow {
                // 流れの基礎問題：解き終えたら履修済みにして、そのまま次のレッスンへ
                QuizPlayerView(title: "基礎問題\(set.letter)・\(lesson.title)",
                               questions: questions, showLessonLink: false,
                               nextStep: flowNextStep,
                               onComplete: { store.markLessonCompleted(lessonId) })
            } else {
                QuizPlayerView(title: "基礎問題\(set.letter)・\(lesson.title)",
                               questions: questions, showLessonLink: false)
            }
        }
        .navigationDestination(isPresented: $showChallenge) {
            QuizPlayerView(title: "中級チャレンジ・\(lesson.title)",
                           questions: challengeIds.compactMap { ContentRepository.shared.question(id: $0) },
                           showLessonLink: false)
        }
        .navigationDestination(isPresented: $showDrill) {
            // 次のレッスンへ（大きいボタン）はそのまま、「もう一度ランダム問題」を選択肢として足す
            QuizPlayerView(title: "ランダム問題・\(lesson.title)",
                           questions: drillQuestions,
                           showLessonLink: false,
                           nextStep: drillNextStep,
                           moreSteps: { drillAgainSteps })
        }
    }

    // MARK: 読む → 基礎問題 → 次のレッスン の流れ

    /// 読み終えたあとに解く1セット：まだ解いていない基礎問題 → なければ確認問題。全部解いていれば nil
    private var flowSet: PracticeSet? {
        let answered = store.answeredQuestionIds()
        for (kind, ids) in [(PracticeSet.Kind.basic, basicIds), (.confirm, lesson.quizIds)] {
            for (i, chunk) in patterns(ids).enumerated() where !chunk.allSatisfy(answered.contains) {
                return PracticeSet(kind: kind, index: i, ids: chunk, flow: true)
            }
        }
        return nil
    }

    /// 読み終えたときの一番大きいボタン
    private var finishStep: LessonFinishStep? {
        if let set = flowSet {
            let name = set.kind == .basic ? "基礎問題" : "確認問題"
            let minutes = max(1, Int((Double(set.ids.count) * 40 / 60).rounded(.up)))
            return LessonFinishStep(title: "\(name)へ（\(set.ids.count)問・約\(minutes)分）") {
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { activeSet = set }
            }
        }
        // 問題を全部解いてあるレッスンは、そのまま次へ
        let id = lesson.id
        if let next = nextLesson {
            return LessonFinishStep(title: "次のレッスンへ：\(next.title)") {
                store.markLessonCompleted(id)
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { goNextLesson(autoStart: true) }
            }
        }
        return LessonFinishStep(title: "このレッスンを終える") { store.markLessonCompleted(id) }
    }

    /// 流れの問題を解き終えたあとの一番大きいボタン
    private var flowNextStep: QuizPlayerView.NextStep? {
        guard let next = nextLesson else { return nil }
        return QuizPlayerView.NextStep(title: "次のレッスンへ：\(next.title)") {
            activeSet = nil
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { goNextLesson(autoStart: true) }
        }
    }

    /// 確認問題を解き終えたときの別の候補：まだ解いていない確認問題 → 全部解いたらランダム問題
    private func confirmMoreSteps(after done: PracticeSet) -> [QuizPlayerView.NextStep] {
        let answered = store.answeredQuestionIds()
        for (i, chunk) in patterns(lesson.quizIds).enumerated()
        where i != done.index && !chunk.allSatisfy(answered.contains) {
            let next = PracticeSet(kind: .confirm, index: i, ids: chunk, flow: done.flow)
            return [QuizPlayerView.NextStep(title: "次の問題へ：確認問題\(next.letter)（\(chunk.count)問）", leads: true) {
                activeSet = nil
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { activeSet = next }
            }]
        }
        guard !drillIds.isEmpty else { return [] }
        let n = min(drillIds.count, drillSessionSize)
        return [QuizPlayerView.NextStep(title: "ランダム問題へ（\(n)問）") {
            activeSet = nil
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { startDrill() }
        }]
    }

    /// ランダム問題を解き終えたときの一番大きいボタン（次のレッスンへ）
    private var drillNextStep: QuizPlayerView.NextStep? {
        guard let next = nextLesson else { return nil }
        return QuizPlayerView.NextStep(title: "次のレッスンへ：\(next.title)") {
            showDrill = false
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { goNextLesson(autoStart: true) }
        }
    }

    /// ランダム問題を解き終えたときの別の候補：別の組み合わせでもう一度
    private var drillAgainSteps: [QuizPlayerView.NextStep] {
        guard !drillIds.isEmpty else { return [] }
        let n = min(drillIds.count, drillSessionSize)
        return [QuizPlayerView.NextStep(title: "もう一度ランダム問題（\(n)問・別の組み合わせ）") {
            showDrill = false
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.45) { startDrill() }
        }]
    }

    /// この画面の中身を次のレッスンに入れ替える。autoStart なら、カード教材をすぐ開く
    private func goNextLesson(autoStart: Bool) {
        guard let next = nextLesson else { return }
        showLongText = false
        lesson = next
        let hasCards = ContentRepository.shared.cards[next.id].map { !$0.units.isEmpty } ?? false
        if autoStart && hasCards && mode != .long {
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.35) { showCards = true }
        }
    }

    /// カード教材の続きの区切り（全部読んだら最初から）
    private func resumeUnit(_ cards: LessonCards) -> Int {
        let done = min(CardProgress.doneUnits(lesson.id), cards.units.count)
        return done > 0 && done < cards.units.count ? done : 0
    }

    /// カードのモードでも長文はいつでも読める（たたんだ状態で置く）
    private var longTextToggle: some View {
        Button {
            withAnimation(.easeOut(duration: 0.2)) { showLongText.toggle() }
        } label: {
            HStack(spacing: Theme.Space.s) {
                Image(systemName: "doc.text").font(.system(size: 14, weight: .semibold))
                Text(showLongText ? "長文の教材をたたむ" : "長文の教材も読む").font(.system(size: 14, weight: .semibold))
                Spacer()
                Image(systemName: "chevron.down").font(.system(size: 12, weight: .bold))
                    .rotationEffect(.degrees(showLongText ? 180 : 0))
            }
            .foregroundStyle(Theme.navy)
            .padding(.horizontal, Theme.Space.l).padding(.vertical, 12)
            .frame(maxWidth: .infinity)
            .background(RoundedRectangle(cornerRadius: 12, style: .continuous).stroke(Theme.line, lineWidth: 1.2))
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("longTextToggle")
    }

    // 基礎問題（STEP 1）→ 確認問題（STEP 2）の2段構え。どちらも5問ずつのパターンA/B/Cから選ぶ
    private var stepsCard: some View {
        let answered = store.answeredQuestionIds()
        let hasBoth = !basicIds.isEmpty && !lesson.quizIds.isEmpty
        return Card {
            VStack(alignment: .leading, spacing: Theme.Space.l) {
                Text("問題に挑戦").font(.system(size: 16, weight: .bold)).foregroundStyle(Theme.navy)

                if !basicIds.isEmpty {
                    VStack(alignment: .leading, spacing: Theme.Space.m) {
                        stepLabel(1, "基礎問題", "レッスンを読んだら、まずここから。解き終えると履修済みになり、そのまま次のレッスンへ進めます。")
                        patternRow(.basic, ids: basicIds, answered: answered)
                    }
                }

                if !lesson.quizIds.isEmpty {
                    VStack(alignment: .leading, spacing: Theme.Space.m) {
                        stepLabel(hasBoth ? 2 : 1, "確認問題", hasBoth ? "本試験に近い形で、用語や手法の使い分けまで問います。力試しや復習に。" : "本試験に近い形で、用語や手法の使い分けまで問います。解き終えると履修済みになります。")
                        patternRow(.confirm, ids: lesson.quizIds, answered: answered)
                    }
                }
            }
        }
    }

    /// パターンA/B/Cのタイル（解き終えたパターンにはチェックが付く）
    private func patternRow(_ kind: PracticeSet.Kind, ids: [String], answered: Set<String>) -> some View {
        let tint = kind == .basic ? Theme.orange : Theme.blue
        let soft = kind == .basic ? Theme.orangeSoft : Theme.blueSoft
        return HStack(spacing: Theme.Space.s) {
            ForEach(Array(patterns(ids).enumerated()), id: \.offset) { index, chunk in
                // 基礎問題は流れの問題として開く（解き終えたら「次のレッスンへ」が出る）
                let set = PracticeSet(kind: kind, index: index, ids: chunk, flow: kind == .basic || basicIds.isEmpty)
                let done = chunk.allSatisfy(answered.contains)
                Button {
                    activeSet = set
                } label: {
                    VStack(spacing: 2) {
                        HStack(spacing: 4) {
                            Text(set.letter).font(.system(size: 20, weight: .bold))
                            if done { Image(systemName: "checkmark.circle.fill").font(.system(size: 14)) }
                        }
                        Text(done ? "解答済み" : "\(chunk.count)問").font(.system(size: 12, weight: .semibold))
                    }
                    .foregroundStyle(done ? .white : tint)
                    .frame(maxWidth: .infinity, minHeight: 64)
                    .background(RoundedRectangle(cornerRadius: Theme.Radius.button, style: .continuous)
                        .fill(done ? tint : soft))
                    .contentShape(Rectangle())
                }
                .buttonStyle(.pressable)
                .accessibilityLabel("\(kind == .basic ? "基礎問題" : "確認問題")パターン\(set.letter)、\(chunk.count)問\(done ? "、解答済み" : "")")
            }
        }
    }

    private func stepLabel(_ number: Int, _ title: String, _ note: String) -> some View {
        HStack(alignment: .top, spacing: Theme.Space.s) {
            Text("\(number)")
                .font(.system(size: 12, weight: .bold)).foregroundStyle(.white)
                .frame(width: 22, height: 22)
                .background(Circle().fill(number == 1 ? Theme.orange : Theme.blue))
            VStack(alignment: .leading, spacing: 2) {
                Text("STEP \(number)・\(title)").font(.system(size: 14, weight: .semibold)).foregroundStyle(Theme.ink)
                Text(note).font(.system(size: 13)).foregroundStyle(Theme.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
            }
        }
    }

    /// 同じ回に並べない問題の組（片方を解くと消去法でもう片方が分かってしまうもの。Web と同じ）
    static let drillApart: [Set<String>] = [["qd-se5-08", "d-se5-07"]]

    /// シャッフル済みの問題から出題分を選ぶ。組の片方がもう入っていれば、もう片方はよける（足りないときだけ埋める）
    static func pickDrill(_ pool: [QuizQuestion], size: Int) -> [QuizQuestion] {
        var out: [QuizQuestion] = [], skipped: [QuizQuestion] = []
        for q in pool where out.count < size {
            if let pair = drillApart.first(where: { $0.contains(q.id) }),
               out.contains(where: { $0.id != q.id && pair.contains($0.id) }) {
                skipped.append(q)
            } else {
                out.append(q)
            }
        }
        for q in skipped where out.count < size { out.append(q) }
        return out
    }

    /// ドリルプールをシャッフルして出題分だけ取り出す
    private func startDrill() {
        let pool = drillIds.compactMap { ContentRepository.shared.question(id: $0) }
        drillQuestions = Self.pickDrill(pool.shuffled(), size: drillSessionSize)
        showDrill = true
    }

    // ランダム問題（このレッスンの範囲から毎回シャッフルして出題し、定着させる）
    private var drillCard: some View {
        Card {
            VStack(alignment: .leading, spacing: Theme.Space.s) {
                HStack(spacing: 6) {
                    Image(systemName: "arrow.triangle.2.circlepath").foregroundStyle(Theme.teal)
                    Text("ランダム問題").font(.system(size: 16, weight: .bold)).foregroundStyle(Theme.navy)
                    Text("シャッフル")
                        .font(.system(size: 10, weight: .bold)).foregroundStyle(Theme.teal)
                        .padding(.horizontal, 6).padding(.vertical, 2)
                        .background(Theme.teal.opacity(0.12)).clipShape(Capsule())
                    Spacer()
                }
                Text("このレッスンの範囲から毎回ランダムに\(drillSessionSize)問を出題します。確認問題に載せきれなかった問題も入っているので、繰り返すほど定着します。")
                    .font(.system(size: 13)).foregroundStyle(Theme.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
                Button {
                    startDrill()
                } label: {
                    HStack {
                        Image(systemName: "square.stack.3d.up.fill")
                        Text("ランダム\(min(drillSessionSize, drillIds.count))問に挑戦（全\(drillIds.count)問）").font(.system(size: 15, weight: .semibold))
                        Spacer()
                        Image(systemName: "chevron.right").font(.system(size: 13))
                    }
                    .foregroundStyle(Theme.teal)
                    .padding(.vertical, 12).padding(.horizontal, 14)
                    .frame(maxWidth: .infinity)
                    .background(RoundedRectangle(cornerRadius: 12).stroke(Theme.teal.opacity(0.5), lineWidth: 1.2))
                }
            }
        }
    }

    // 講義動画で聞く（YouTube を開く）
    private func lectureVideoCard(url: URL, minutes: Int?) -> some View {
        Link(destination: url) {
            HStack(spacing: Theme.Space.s) {
                Image(systemName: "play.rectangle.fill")
                    .font(.system(size: 22)).foregroundStyle(Theme.red)
                VStack(alignment: .leading, spacing: 2) {
                    Text("講義動画で聞く").font(.system(size: 15, weight: .bold)).foregroundStyle(Theme.navy)
                    Text("\(minutes.map { "約\($0)分・" } ?? "")YouTube・流し聞きで覚える")
                        .font(.system(size: 12)).foregroundStyle(Theme.inkSoft)
                }
                Spacer(minLength: 0)
                Image(systemName: "arrow.up.right").font(.system(size: 13, weight: .bold)).foregroundStyle(Theme.inkSoft)
            }
            .padding(.vertical, 12).padding(.horizontal, 14)
            .frame(maxWidth: .infinity)
            .background(RoundedRectangle(cornerRadius: 12).stroke(Theme.red.opacity(0.45), lineWidth: 1.2))
        }
        .accessibilityIdentifier("lessonLectureVideo")
    }

    // 中級チャレンジ（試験範囲内で、シナリオ型の難問に挑戦）
    private var challengeCard: some View {
        Card {
            VStack(alignment: .leading, spacing: Theme.Space.s) {
                HStack(spacing: 6) {
                    Image(systemName: "flame.fill").foregroundStyle(Theme.orange)
                    Text("中級チャレンジ").font(.system(size: 16, weight: .bold)).foregroundStyle(Theme.navy)
                    Text("やや難")
                        .font(.system(size: 10, weight: .bold)).foregroundStyle(Theme.orange)
                        .padding(.horizontal, 6).padding(.vertical, 2)
                        .background(Theme.orangeSoft).clipShape(Capsule())
                    Spacer()
                }
                Text("基礎が身についたら腕試し。\(ExamInfo.examShortName)の範囲内で、状況判断が必要なシナリオ問題に挑戦します。")
                    .font(.system(size: 13)).foregroundStyle(Theme.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
                Button {
                    showChallenge = true
                } label: {
                    HStack {
                        Image(systemName: "bolt.fill")
                        Text("挑戦する（\(challengeIds.count)問）").font(.system(size: 15, weight: .semibold))
                        Spacer()
                        Image(systemName: "chevron.right").font(.system(size: 13))
                    }
                    .foregroundStyle(Theme.orange)
                    .padding(.vertical, 12).padding(.horizontal, 14)
                    .frame(maxWidth: .infinity)
                    .background(RoundedRectangle(cornerRadius: 12).stroke(Theme.orange.opacity(0.5), lineWidth: 1.2))
                }
            }
        }
    }

    @ViewBuilder private var completionButton: some View {
        if isDone {
            Button {
                store.unmarkLessonCompleted(lesson.id)
            } label: {
                Label("履修済みを取り消す", systemImage: "arrow.uturn.left")
                    .font(.system(size: 14, weight: .semibold))
                    .foregroundStyle(Theme.inkSoft)
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 12)
                    .background(RoundedRectangle(cornerRadius: 12).stroke(Theme.inkSoft.opacity(0.3), lineWidth: 1))
            }
        } else {
            Button {
                store.markLessonCompleted(lesson.id)
            } label: {
                Label("このレッスンを履修済みにする", systemImage: "checkmark.circle")
                    .font(.system(size: 15, weight: .semibold))
                    .foregroundStyle(Theme.green)
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 12)
                    .background(RoundedRectangle(cornerRadius: 12).fill(Theme.green.opacity(0.10)))
            }
        }
    }
}
