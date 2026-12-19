import SwiftUI

/// 演習・復習・今日のタスクで使う問題プレイヤー（1問ずつ・即時解説）。
/// 「前へ」で1つ前の問題に戻り、回答・正誤・解説を保持したまま見返せる。
struct QuizPlayerView: View {
    let title: String
    /// 出題セットは初回に @State へ固定する。
    /// （呼び出し側が shuffled() で渡すと、親の再描画で配列が作り直され
    ///   index はそのままで別の問題に化けるため。@State で初期値のみ採用して固定）
    @State private var questions: [QuizQuestion]

    @EnvironmentObject var store: StudyStore
    @Environment(\.dismiss) private var dismiss

    /// 全問終了時に一度だけ呼ばれる（レッスンの履修済みマークなどに使用）。
    private let onComplete: (() -> Void)?
    /// 解説に「この分野の解説レッスンへ」導線を出すか（レッスンから起動した場合は循環を避けて false）。
    private let showLessonLink: Bool

    /// 途中で閉じても続きから再開できるようにするか（レッスン完了処理のあるセッションは保存しない）
    private let resumable: Bool
    /// レッスンの流れで開いたときの「次にやること」（例：次のレッスンへ）。終了画面の一番大きいボタンになる
    private let nextStep: NextStep?
    /// 終了画面で「次にやること」の別の候補（例：別の確認問題・ランダム問題）。解き終えた時点の状態で作る
    private let moreSteps: (() -> [NextStep])?

    struct NextStep {
        let title: String
        /// true なら「次のレッスン」より上に一番大きいボタンで出す（同じレッスンの続きの問題がまだあるとき）
        var leads: Bool = false
        let action: () -> Void
    }

    init(title: String, questions: [QuizQuestion], showLessonLink: Bool = true,
         nextStep: NextStep? = nil, moreSteps: (() -> [NextStep])? = nil,
         onComplete: (() -> Void)? = nil) {
        self.title = title
        self.moreSteps = moreSteps
        _questions = State(initialValue: questions)
        self.onComplete = onComplete
        self.showLessonLink = showLessonLink
        self.nextStep = nextStep
        self.resumable = onComplete == nil
    }

    /// 保存しておいた途中セッションから再開する
    init(resuming session: QuizSession, questions: [QuizQuestion]) {
        self.title = session.title
        _questions = State(initialValue: questions)
        self.onComplete = nil
        self.showLessonLink = true
        self.nextStep = nil
        self.moreSteps = nil
        self.resumable = true
        _index = State(initialValue: min(session.index, max(0, questions.count - 1)))
        _selectedByIndex = State(initialValue: session.selectedByIndex)
        _submittedIndices = State(initialValue: session.submittedIndices)
        _resultByIndex = State(initialValue: session.resultByIndex)
        _hintLevelByIndex = State(initialValue: session.hintLevelByIndex)
        _hintTextByIndex = State(initialValue: session.hintTextByIndex)
        _eliminatedByIndex = State(initialValue: session.eliminatedByIndex)
        _hintUsedIndices = State(initialValue: session.hintUsedIndices)
    }

    @State private var index = 0
    /// 問題インデックスごとの選択状態（戻っても保持）
    @State private var selectedByIndex: [Int: Set<Int>] = [:]
    /// 答え合わせ済みの問題インデックス
    @State private var submittedIndices: Set<Int> = []
    /// 問題インデックスごとの正誤（採点は1回だけ記録）
    @State private var resultByIndex: [Int: Bool] = [:]
    @State private var finished = false

    /// 問題インデックスごとのヒント段階（0=未使用 1=着眼点 2=選択肢しぼり込み）
    @State private var hintLevelByIndex: [Int: Int] = [:]
    /// 表示中のヒント文（毎回組み立て直さないよう保持）
    @State private var hintTextByIndex: [Int: String] = [:]
    /// しぼり込みで薄くする選択肢
    @State private var eliminatedByIndex: [Int: Set<Int>] = [:]
    /// ヒントを使って答えた問題（正解でも復習リストに残す）
    @State private var hintUsedIndices: Set<Int> = []
    /// 正解したが「自信なし」と押した問題（明日の復習に入れた）
    @State private var unsureIndices: Set<Int> = []
    @State private var doneAppeared = false
    /// 問題の途中で開く教材シート
    @State private var readerItem: LessonReaderItem?
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    /// 「要確認」の印を付けた問題
    @State private var flaggedIds: Set<String> = Set(QuestionFlags.ids(examKey: ExamContext.current.key))

    private var current: QuizQuestion { questions[index] }
    private var selected: Set<Int> { selectedByIndex[index] ?? [] }
    private var isSubmitted: Bool { submittedIndices.contains(index) }
    private var hintLevel: Int { hintLevelByIndex[index] ?? 0 }
    private var eliminated: Set<Int> { eliminatedByIndex[index] ?? [] }
    private var usedHint: Bool { hintUsedIndices.contains(index) }
    private var correctCount: Int { resultByIndex.values.filter { $0 }.count }
    /// 残りの目安（1問約40秒）。終わりが見えると始めやすく、やめ時も分かる
    private var remainingLabel: String {
        let left = max(0, questions.count - index - (isSubmitted ? 1 : 0))
        if left == 0 { return "これで最後" }
        return "残り約\(max(1, Int((Double(left) * 40 / 60).rounded(.up))))分"
    }

    var body: some View {
        ZStack {
            AppBackground()
            if finished {
                summaryView
            } else if questions.isEmpty {
                let e = Self.emptyCopy(for: title)
                EmptyStateView(icon: "tray", title: e.title, message: e.message,
                               image: "EmptyNote", actionTitle: "戻る") { dismiss() }
            } else {
                quizView
            }
        }
        .navigationTitle(title)
        .navigationBarTitleDisplayMode(.inline)
        .sheet(item: $readerItem) { LessonReaderSheet(item: $0) }
        // 答え合わせ・問題移動のたびに途中経過を保存（閉じても続きから戻れるように）
        .onChange(of: submittedIndices) { saveSession() }
        .onChange(of: index) { saveSession() }
        .onChange(of: finished) { if finished && resumable { QuizSessionStore.clear(examKey: ExamContext.current.key) } }
    }

    private func saveSession() {
        // 1問も答え合わせしていないセッションは保存しない（前の途中セッションを消さないため）
        guard resumable, !finished, questions.count >= 2, !submittedIndices.isEmpty else { return }
        let s = QuizSession(title: title, questionIds: questions.map(\.id), index: index,
                            selectedByIndex: selectedByIndex, submittedIndices: submittedIndices,
                            resultByIndex: resultByIndex, hintLevelByIndex: hintLevelByIndex,
                            hintTextByIndex: hintTextByIndex, eliminatedByIndex: eliminatedByIndex,
                            hintUsedIndices: hintUsedIndices, savedAt: .now)
        QuizSessionStore.save(s, examKey: ExamContext.current.key)
    }

    // MARK: - 出題

    private var quizView: some View {
        VStack(spacing: 0) {
            // 進捗
            VStack(spacing: 6) {
                HStack {
                    Text("\(index + 1) / \(questions.count)問")
                        .font(.system(size: 13, weight: .semibold)).foregroundStyle(Theme.inkSoft)
                    Text(remainingLabel).font(.system(size: 12)).foregroundStyle(Theme.inkSoft)
                    Spacer()
                    DomainChip(domain: current.domain)
                    // 解いている途中でも教材を開ける（答える前は答えが分からないよう強調しない）
                    if !isSubmitted, let lesson = ContentRepository.shared.lesson(forQuestion: current) {
                        Button {
                            // 答える前に教材を見たら、正解しても「自力」とは数えない（復習に残す）
                            hintUsedIndices.insert(index)
                            readerItem = LessonReaderItem(lesson: lesson, focusKey: nil)
                        } label: {
                            Label("教材", systemImage: "book")
                                .font(.system(size: 13, weight: .bold))
                                .foregroundStyle(Theme.navy)
                                .padding(.horizontal, 12)
                                .frame(minHeight: 34)
                                .background(Theme.card)
                                .clipShape(Capsule())
                                .overlay(Capsule().stroke(Theme.line, lineWidth: 1))
                        }
                        .buttonStyle(.plain)
                        .accessibilityLabel("この問題の教材を開く")
                        .accessibilityIdentifier("openLesson")
                    }
                }
                ProgressBar(value: Double(index) / Double(questions.count))
            }
            .padding(Theme.Space.l)

            ScrollView {
                VStack(alignment: .leading, spacing: Theme.Space.l) {
                    // 問題文
                    Card {
                        VStack(alignment: .leading, spacing: Theme.Space.s) {
                            if current.isMultipleSelect {
                                TagChip(text: "複数選択（\(current.correctAnswers.count)つ選ぶ）", color: Theme.teal)
                            }
                            GlossaryText(text: current.question,
                                         size: 17, weight: .semibold, color: Theme.ink)
                        }
                    }

                    // 選択肢
                    VStack(spacing: Theme.Space.s) {
                        ForEach(Array(current.choices.enumerated()), id: \.offset) { i, choice in
                            choiceRow(i, choice)
                                .accessibilityIdentifier("choice_\(i)")
                        }
                    }

                    // ヒント（回答前だけ。押した人にだけ開く）
                    // まず自力で選択肢を読んでもらうため、選択肢の下に置く。
                    if !isSubmitted { hintSection }

                    if isSubmitted { explanationCard }
                }
                .padding(.horizontal, Theme.Space.l)
                .padding(.bottom, 120)
            }

            // 下部アクション（前へ / 答え合わせ・次へ）
            HStack(spacing: Theme.Space.m) {
                if index > 0 {
                    SecondaryButton(title: "前へ", icon: "chevron.left") { goPrevious() }
                        .frame(maxWidth: 130)
                }
                if !isSubmitted {
                    PrimaryButton(title: "答え合わせ", enabled: !selected.isEmpty) { submit() }
                } else {
                    PrimaryButton(title: index + 1 < questions.count ? "次の問題へ" : "結果を見る",
                                  icon: "arrow.right") { goNext() }
                }
            }
            .padding(Theme.Space.l)
            .background(.ultraThinMaterial)
        }
    }

    private func choiceRow(_ i: Int, _ choice: String) -> some View {
        let isSelected = selected.contains(i)
        let isCorrect = current.correctAnswers.contains(i)
        // ヒントで消した選択肢（答え合わせ後は通常表示に戻す）
        let isEliminated = !isSubmitted && eliminated.contains(i)
        var bg = Theme.card
        var border = Theme.line
        var icon = "circle"
        var iconColor = Theme.line
        if isEliminated {
            icon = "minus.circle"
            iconColor = Theme.inkSoft.opacity(0.6)
        } else if isSubmitted {
            if isCorrect { bg = Theme.green.opacity(0.10); border = Theme.green; icon = "checkmark.circle.fill"; iconColor = Theme.green }
            else if isSelected { bg = Theme.red.opacity(0.10); border = Theme.red; icon = "xmark.circle.fill"; iconColor = Theme.red }
        } else if isSelected {
            bg = Theme.blueSoft; border = Theme.blue; icon = "largecircle.fill.circle"; iconColor = Theme.blue
        }
        return Button {
            guard !isSubmitted, !isEliminated else { return }
            toggle(i)
        } label: {
            HStack(alignment: .top, spacing: Theme.Space.m) {
                Image(systemName: icon).foregroundStyle(iconColor).font(.system(size: 20))
                Text(choice).font(.system(size: 15)).foregroundStyle(Theme.ink)
                    .strikethrough(isEliminated, color: Theme.inkSoft)
                    .fixedSize(horizontal: false, vertical: true)
                Spacer(minLength: 0)
            }
            .padding(Theme.Space.m)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(bg)
            .clipShape(RoundedRectangle(cornerRadius: Theme.Radius.chip))
            .overlay(RoundedRectangle(cornerRadius: Theme.Radius.chip).stroke(border, lineWidth: 1.2))
            .opacity(isEliminated ? 0.45 : 1)
        }
        .buttonStyle(.plain)
        .disabled(isEliminated)
    }

    // MARK: - ヒント

    /// 未使用なら誘導ボタン、使用後はヒントカード
    @ViewBuilder
    private var hintSection: some View {
        if hintLevel == 0 {
            Button { revealHint() } label: {
                HStack(spacing: Theme.Space.s) {
                    Image(systemName: "lightbulb").font(.system(size: 15, weight: .semibold))
                    Text("わからない時はヒント").font(.system(size: 14, weight: .semibold))
                    Spacer(minLength: 0)
                    Image(systemName: "chevron.down").font(.system(size: 11, weight: .bold))
                }
                .foregroundStyle(Theme.orange)
                .padding(.horizontal, Theme.Space.m)
                .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                .background(Theme.orangeSoft.opacity(0.55))
                .clipShape(RoundedRectangle(cornerRadius: Theme.Radius.chip))
                .overlay(RoundedRectangle(cornerRadius: Theme.Radius.chip)
                    .stroke(Theme.orange.opacity(0.35), lineWidth: 1))
            }
            .buttonStyle(.plain)
        } else {
            hintCard
        }
    }

    private var hintCard: some View {
        VStack(alignment: .leading, spacing: Theme.Space.s) {
            HStack(spacing: 6) {
                Image(systemName: "lightbulb.fill").foregroundStyle(Theme.orange).font(.system(size: 14))
                Text("ヒント").font(.system(size: 13, weight: .bold)).foregroundStyle(Theme.orange)
                Spacer(minLength: 0)
            }
            GlossaryText(text: hintTextByIndex[index] ?? "", size: 14, color: Theme.ink)
            Text("ヒントを使った問題は、正解でも復習リストに残します。")
                .font(.system(size: 11)).foregroundStyle(Theme.inkSoft)
                .fixedSize(horizontal: false, vertical: true)

            if hintLevel == 1 {
                if HintBuilder.canEliminate(current) {
                    Button { revealHint() } label: {
                        HStack(spacing: 6) {
                            Image(systemName: "wand.and.stars").font(.system(size: 13, weight: .semibold))
                            Text("まだ迷う：選択肢をしぼる").font(.system(size: 13, weight: .bold))
                        }
                        .foregroundStyle(Theme.orange)
                        .padding(.horizontal, Theme.Space.m)
                        .frame(minHeight: 40)
                        .background(Theme.card)
                        .clipShape(RoundedRectangle(cornerRadius: 10))
                        .overlay(RoundedRectangle(cornerRadius: 10)
                            .stroke(Theme.orange.opacity(0.45), lineWidth: 1))
                    }
                    .buttonStyle(.plain)
                }
            } else {
                eliminationReasons
            }

            // 3段目：それでも分からなければ教材へ（答える前なので強調はしない）
            if hintLevel >= 1, let lesson = ContentRepository.shared.lesson(forQuestion: current) {
                Button {
                    hintUsedIndices.insert(index)
                    readerItem = LessonReaderItem(lesson: lesson, focusKey: nil)
                } label: {
                    HStack(spacing: 6) {
                        Image(systemName: "book").font(.system(size: 13, weight: .semibold))
                        Text("教材で確かめる").font(.system(size: 13, weight: .bold))
                        Spacer(minLength: 0)
                        Image(systemName: "chevron.right").font(.system(size: 11, weight: .bold))
                    }
                    .foregroundStyle(Theme.navy)
                    .padding(.horizontal, Theme.Space.m)
                    .frame(maxWidth: .infinity, minHeight: 40)
                    .background(Theme.card)
                    .clipShape(RoundedRectangle(cornerRadius: 10))
                    .overlay(RoundedRectangle(cornerRadius: 10).stroke(Theme.navy.opacity(0.25), lineWidth: 1))
                }
                .buttonStyle(.plain)
                .accessibilityHint("この問題のレッスンを開きます")
            }
        }
        .padding(Theme.Space.m)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Theme.orangeSoft.opacity(0.55))
        .clipShape(RoundedRectangle(cornerRadius: Theme.Radius.chip))
        .overlay(RoundedRectangle(cornerRadius: Theme.Radius.chip)
            .stroke(Theme.orange.opacity(0.3), lineWidth: 1))
    }

    /// 2段目：消した選択肢と「なぜ違うか」
    private var eliminationReasons: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text("違う選択肢を薄くしました。理由も読んでから、残りから選びましょう。")
                .font(.system(size: 12)).foregroundStyle(Theme.inkSoft)
                .fixedSize(horizontal: false, vertical: true)
            ForEach(eliminated.sorted(), id: \.self) { i in
                VStack(alignment: .leading, spacing: 2) {
                    Text(current.choices[i])
                        .font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.inkSoft)
                        .strikethrough(true, color: Theme.inkSoft.opacity(0.6))
                        .lineLimit(2)
                    Text(HintBuilder.reason(for: i, in: current) ?? "この選択肢は当てはまりません。")
                        .font(.system(size: 13)).foregroundStyle(Theme.ink)
                        .fixedSize(horizontal: false, vertical: true)
                }
                .padding(.vertical, 6).padding(.horizontal, 10)
                .frame(maxWidth: .infinity, alignment: .leading)
                .background(Theme.card.opacity(0.8))
                .clipShape(RoundedRectangle(cornerRadius: 8))
            }
        }
    }

    /// ヒントを1段階進める
    private func revealHint() {
        guard !isSubmitted else { return }
        withAnimation(.easeOut(duration: 0.2)) {
            switch hintLevel {
            case 0:
                hintTextByIndex[index] = HintBuilder.focusHint(
                    for: current, glossary: ContentRepository.shared.glossary,
                    hints: ContentRepository.shared.hints)
                hintLevelByIndex[index] = 1
            default:
                let drop = HintBuilder.eliminatedChoices(for: current)
                eliminatedByIndex[index] = drop
                // 消した選択肢を選んでいたら外す
                if var sel = selectedByIndex[index] {
                    sel.subtract(drop)
                    selectedByIndex[index] = sel
                }
                hintLevelByIndex[index] = 2
            }
            hintUsedIndices.insert(index)
        }
    }

    // MARK: - 解説

    private var explanationCard: some View {
        let isCorrect = current.isCorrect(selected: selected)
        return Card {
            VStack(alignment: .leading, spacing: Theme.Space.m) {
                HStack(spacing: Theme.Space.s) {
                    Image(systemName: isCorrect ? "checkmark.seal.fill" : "xmark.seal.fill")
                        .foregroundStyle(isCorrect ? Theme.green : Theme.red)
                    Text(isCorrect ? "正解！" : "残念、不正解")
                        .font(.system(size: 17, weight: .bold))
                        .foregroundStyle(isCorrect ? Theme.green : Theme.red)
                    if usedHint {
                        TagChip(text: "ヒント使用", color: Theme.orange)
                    }
                    Spacer()
                    bookmarkButton
                }

                // ヒントつきの正解は「自力」ではないので、復習リストに残すことを伝える
                if usedHint && isCorrect {
                    Text("ヒントや教材を使ったので、この問題は復習リストに残します。")
                        .font(.system(size: 12)).foregroundStyle(Theme.inkSoft)
                }

                // 正解でも当てずっぽうなら、明日の復習に回せる
                if isCorrect && !usedHint {
                    unsureButton
                }

                Divider()

                labeledBlock("解説", current.explanation, color: Theme.navy)

                // 不正解選択肢の理由
                if !current.wrongChoiceExplanations.isEmpty {
                    VStack(alignment: .leading, spacing: 6) {
                        Text("他の選択肢").font(.system(size: 13, weight: .bold)).foregroundStyle(Theme.inkSoft)
                        ForEach(current.choices.indices, id: \.self) { i in
                            if let reason = current.wrongReason(for: i) {
                                HStack(alignment: .top, spacing: 6) {
                                    Text("×").foregroundStyle(Theme.red).font(.system(size: 14, weight: .bold))
                                    GlossaryText(text: reason, size: 13, color: Theme.ink)
                                }
                            }
                        }
                    }
                }

                if let note = current.beginnerNote {
                    HStack(alignment: .top, spacing: 6) {
                        Image(systemName: "lightbulb.fill").foregroundStyle(Theme.orange).font(.system(size: 13))
                        GlossaryText(text: note, size: 13, color: Theme.ink)
                    }
                    .padding(Theme.Space.s)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .background(Theme.orangeSoft)
                    .clipShape(RoundedRectangle(cornerRadius: 8))
                }

                // 出典（マニュアルの該当ページ）。どこを読み直せばよいかが分かる。
                if let source = current.source, !source.isEmpty {
                    HStack(alignment: .top, spacing: 5) {
                        Image(systemName: "doc.text").font(.system(size: 11))
                        Text(source).font(.system(size: 11))
                            .fixedSize(horizontal: false, vertical: true)
                    }
                    .foregroundStyle(Theme.inkSoft)
                    .frame(maxWidth: .infinity, alignment: .leading)
                }

                // この問題の教材をシートで開く。答えの言葉が載っている所を強調してスクロールする。
                // シートなので画面は移動せず、閉じればこの問題に戻る（レッスン画面から来ても入れ子にならない）。
                if let lesson = ContentRepository.shared.lesson(forQuestion: current) {
                    Button {
                        readerItem = LessonReaderItem(lesson: lesson, focusKey: LessonText.answerKey(current))
                    } label: {
                        HStack(spacing: Theme.Space.s) {
                            Image(systemName: "text.book.closed.fill").foregroundStyle(Theme.blue)
                            VStack(alignment: .leading, spacing: 1) {
                                Text("この問題の教材を読む（答えの所に印）").font(.system(size: 12, weight: .semibold)).foregroundStyle(Theme.inkSoft)
                                Text(lesson.title).font(.system(size: 14, weight: .bold)).foregroundStyle(Theme.blue)
                                    .fixedSize(horizontal: false, vertical: true)
                            }
                            Spacer(minLength: 0)
                            Image(systemName: "chevron.right").foregroundStyle(Theme.blue).font(.system(size: 12))
                        }
                        .padding(Theme.Space.m)
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .background(Theme.blueSoft)
                        .clipShape(RoundedRectangle(cornerRadius: 10))
                    }
                    .buttonStyle(.plain)
                }

                flagButton
            }
        }
    }

    /// 内容がおかしいと感じた問題に「要確認」の印を付ける（設定からまとめて送れる）
    private var flagButton: some View {
        let on = flaggedIds.contains(current.id)
        return Button {
            QuestionFlags.toggle(current.id, examKey: ExamContext.current.key)
            flaggedIds = Set(QuestionFlags.ids(examKey: ExamContext.current.key))
            UIImpactFeedbackGenerator(style: .light).impactOccurred()
        } label: {
            Label(on ? "要確認に入れました（設定から送れます）" : "内容がおかしい？ 要確認に入れる",
                  systemImage: on ? "flag.fill" : "flag")
                .font(.system(size: 12, weight: .semibold))
                .foregroundStyle(on ? Theme.red : Theme.inkSoft)
                .frame(minHeight: 32)
        }
        .buttonStyle(.plain)
        .frame(maxWidth: .infinity, alignment: .trailing)
    }

    private var unsureButton: some View {
        let done = unsureIndices.contains(index)
        return Button {
            guard !done else { return }
            store.markUnsure(questionId: current.id)
            unsureIndices.insert(index)
            UIImpactFeedbackGenerator(style: .light).impactOccurred()
        } label: {
            HStack(spacing: 6) {
                Image(systemName: done ? "checkmark.circle.fill" : "questionmark.circle")
                    .font(.system(size: 15, weight: .semibold))
                Text(done ? "明日の復習に入れました" : "自信なし（明日もう一度出す）")
                    .font(.system(size: 13, weight: .semibold))
            }
            .foregroundStyle(done ? Theme.green : Theme.navy)
            .padding(.horizontal, 12).frame(minHeight: 36)
            .background(done ? Theme.green.opacity(0.10) : Theme.navy.opacity(0.06))
            .clipShape(Capsule())
            .overlay(Capsule().strokeBorder(done ? Theme.green.opacity(0.4) : Theme.navy.opacity(0.18)))
        }
        .buttonStyle(.plain)
        .disabled(done)
        .accessibilityHint(done ? "" : "正解でも、明日の復習リストに入れます")
    }

    private func labeledBlock(_ label: String, _ text: String, color: Color) -> some View {
        VStack(alignment: .leading, spacing: 4) {
            Text(label).font(.system(size: 13, weight: .bold)).foregroundStyle(color)
            GlossaryText(text: text, size: 14, color: Theme.ink)
        }
    }

    /// 問題が0件のときの見出しと説明（どの入口から来たかで変える）
    static func emptyCopy(for title: String) -> (title: String, message: String) {
        if title.contains("復習") {
            return ("いま復習する問題はありません",
                    "間違えた問題や「自信なし」にした問題が、日をおいてここに出てきます。今日は新しい問題に進みましょう。")
        }
        if title.contains("お気に入り") {
            return ("お気に入りはまだありません",
                    "問題の画面で星のボタンを押すと、あとで見返したい問題がここに集まります。")
        }
        return ("問題がありません", "別の分野を選んでみてください。")
    }

    private var bookmarkButton: some View {
        Button {
            store.toggleBookmark(current.id)
        } label: {
            Image(systemName: store.isBookmarked(current.id) ? "star.fill" : "star")
                .foregroundStyle(store.isBookmarked(current.id) ? Theme.orange : Theme.inkSoft)
        }
    }

    // MARK: - サマリ

    private var summaryView: some View {
        let rate = questions.isEmpty ? 0 : Double(correctCount) / Double(questions.count)
        return ScrollView {
            VStack(spacing: Theme.Space.xl) {
                // 完了の手応え：ノートにチェックが付いた3Dイラスト（ふわっと出す）
                Image("SessionDone")
                    .resizable().scaledToFit()
                    .frame(width: 168, height: 168)
                    .scaleEffect(doneAppeared || reduceMotion ? 1 : 0.7)
                    .opacity(doneAppeared || reduceMotion ? 1 : 0)
                    .padding(.top, Theme.Space.xl)
                    .accessibilityHidden(true)
                    .onAppear {
                        withAnimation(.spring(response: 0.35, dampingFraction: 0.7)) { doneAppeared = true }
                        UINotificationFeedbackGenerator().notificationOccurred(.success)
                    }

                VStack(spacing: Theme.Space.s) {
                    Text("1区切り完了").font(.system(size: 14, weight: .bold)).foregroundStyle(Theme.green)
                        .padding(.horizontal, 14).padding(.vertical, 5)
                        .background(Capsule().fill(Theme.green.opacity(0.12)))
                    HStack(alignment: .firstTextBaseline, spacing: 4) {
                        Text("\(correctCount)").font(.system(size: 44, weight: .heavy, design: .rounded))
                            .foregroundStyle(rate >= 0.7 ? Theme.green : Theme.navy)
                        Text("/ \(questions.count)問正解").font(.system(size: 18, weight: .bold)).foregroundStyle(Theme.inkSoft)
                    }
                    .accessibilityElement(children: .combine)
                }

                Text(summaryMessage)
                    .font(.system(size: 16, weight: .semibold)).foregroundStyle(Theme.navy)
                    .multilineTextAlignment(.center)

                if store.dueReviewCount > 0 {
                    Text("復習リスト：\(store.dueReviewCount)問").captionStyle()
                }

                VStack(spacing: Theme.Space.m) {
                    let extras = moreSteps?() ?? []
                    if nextStep != nil || !extras.isEmpty {
                        // 次のレッスン（一番大きいボタン）と、別の候補（別の確認問題・ランダム問題）から選べる
                        // 同じレッスンの続きの問題が残っていれば、それを一番上の大きいボタンにする。
                        // 全部解き終えたら「次のレッスン」が一番大きいボタン（ランダム問題はその下）
                        let lead = extras.first?.leads == true
                        if lead {
                            PrimaryButton(title: extras[0].title, icon: "arrow.right") { extras[0].action() }
                                .accessibilityIdentifier("flowMore0")
                        }
                        if nextStep != nil { overallProgress }
                        if let nextStep {
                            if lead {
                                SecondaryButton(title: nextStep.title, icon: "arrow.right") { nextStep.action() }
                                    .accessibilityIdentifier("flowNext")
                            } else {
                                PrimaryButton(title: nextStep.title, icon: "arrow.right") { nextStep.action() }
                                    .accessibilityIdentifier("flowNext")
                            }
                        }
                        ForEach(extras.indices.filter { !(lead && $0 == 0) }, id: \.self) { i in
                            if nextStep == nil && i == 0 {
                                PrimaryButton(title: extras[i].title, icon: "arrow.right") { extras[i].action() }
                                    .accessibilityIdentifier("flowMore\(i)")
                            } else {
                                SecondaryButton(title: extras[i].title, icon: "list.bullet") { extras[i].action() }
                                    .accessibilityIdentifier("flowMore\(i)")
                            }
                        }
                        if !missedQuestions.isEmpty {
                            SecondaryButton(title: "間違えた\(missedQuestions.count)問をもう一度",
                                            icon: "arrow.clockwise") { retryMissed() }
                        }
                        Button("今日はここまで") { dismiss() }
                            .font(.system(size: 14, weight: .semibold)).foregroundStyle(Theme.inkSoft)
                            .padding(.vertical, 6)
                    } else if !missedQuestions.isEmpty {
                        PrimaryButton(title: "間違えた\(missedQuestions.count)問をもう一度",
                                      icon: "arrow.clockwise") { retryMissed() }
                        SecondaryButton(title: "今日はここまで", icon: "checkmark") { dismiss() }
                    } else {
                        PrimaryButton(title: "今日はここまで", icon: "checkmark") { dismiss() }
                        let extra = extraQuestions(2)
                        if extra.count == 2 {
                            SecondaryButton(title: "あと2問だけ（約1分）", icon: "plus") { startExtra(extra) }
                        }
                    }
                }
                .padding(.horizontal, Theme.Space.xl)
            }
            .padding(Theme.Space.l)
        }
    }

    /// このセッションで間違えた問題（出題順）
    private var missedQuestions: [QuizQuestion] {
        resultByIndex.filter { !$0.value }.keys.sorted()
            .compactMap { questions.indices.contains($0) ? questions[$0] : nil }
    }

    private var summaryMessage: String {
        if missedQuestions.isEmpty { return "全問正解！この調子です。" }
        return "間違えた\(missedQuestions.count)問を復習リストに入れました。すぐに復習できます。"
    }

    // MARK: - 操作

    /// おかわり用の問題：復習待ちを優先し、なければ同じ分野から未出題のもの
    private func extraQuestions(_ n: Int) -> [QuizQuestion] {
        let used = Set(questions.map(\.id))
        var picks = store.dueReviewQuestions(limit: 20).filter { !used.contains($0.id) }
        if picks.count < n, let domain = questions.first?.domain {
            let more = ContentRepository.shared.questions(in: domain).filter { q in
                !used.contains(q.id) && !picks.contains(where: { $0.id == q.id })
            }
            picks += more.shuffled()
        }
        return Array(picks.prefix(n))
    }

    private func startExtra(_ extra: [QuizQuestion]) {
        questions = extra
        index = 0
        selectedByIndex = [:]
        submittedIndices = []
        resultByIndex = [:]
        hintLevelByIndex = [:]
        hintTextByIndex = [:]
        eliminatedByIndex = [:]
        hintUsedIndices = []
        finished = false
    }

    /// 間違えた問題だけでセッションをやり直す
    private func retryMissed() {
        let missed = missedQuestions
        guard !missed.isEmpty else { return }
        questions = missed
        index = 0
        selectedByIndex = [:]
        submittedIndices = []
        resultByIndex = [:]
        hintLevelByIndex = [:]
        hintTextByIndex = [:]
        eliminatedByIndex = [:]
        hintUsedIndices = []
        finished = false
    }

    private func toggle(_ i: Int) {
        var set = selectedByIndex[index] ?? []
        if current.isMultipleSelect {
            if set.contains(i) { set.remove(i) } else { set.insert(i) }
        } else {
            set = [i]
        }
        selectedByIndex[index] = set
    }

    private func submit() {
        guard !isSubmitted else { return }
        submittedIndices.insert(index)
        let correct = current.isCorrect(selected: selected)
        resultByIndex[index] = correct
        // 採点・履歴記録は各問1回だけ
        store.recordAnswer(question: current, correct: correct, usedHint: usedHint)
    }

    /// 次のレッスンへ進むか選ぶところに出す、この資格全体の進み具合（達成感のため）
    private var overallProgress: some View {
        let total = max(1, ContentRepository.shared.lessons.count)
        let done = min(store.completedLessonCount, total)
        let pct = Int((Double(done) / Double(total) * 100).rounded(.down))
        return VStack(alignment: .leading, spacing: Theme.Space.s) {
            HStack(alignment: .firstTextBaseline) {
                Text("全体の進み具合").font(.system(size: 13, weight: .semibold)).foregroundStyle(Theme.inkSoft)
                Spacer()
                Text("\(pct)%").font(.system(size: 22, weight: .bold)).foregroundStyle(Theme.green).monospacedDigit()
            }
            ProgressBar(value: Double(done) / Double(total), color: Theme.green, height: 8)
            Text(done >= total ? "全\(total)レッスンを履修しました" : "レッスン \(done)/\(total)本・あと\(total - done)本")
                .font(.system(size: 12, weight: .medium)).foregroundStyle(Theme.inkSoft).monospacedDigit()
        }
        .padding(Theme.Space.m)
        .background(RoundedRectangle(cornerRadius: 12, style: .continuous).fill(Theme.green.opacity(0.08)))
        .accessibilityElement(children: .combine)
        .accessibilityIdentifier("overallProgress")
    }

    private func goPrevious() {
        if index > 0 { index -= 1 }
    }

    private func goNext() {
        if index + 1 < questions.count {
            index += 1
        } else {
            finished = true
            onComplete?()
        }
    }
}
