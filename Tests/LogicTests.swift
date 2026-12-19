import XCTest
import SwiftData
@testable import VBAnote

/// 純粋ロジックのユニットテスト（永続化やバンドルに依存しない部分を検証）。
final class LogicTests: XCTestCase {

    // MARK: - 間隔反復

    func testSpacedRepetitionAdvancesOnCorrect() {
        let r = SpacedRepetition.next(currentLevel: 0, correct: true)
        XCTAssertEqual(r.level, 1)               // 段階が進む
    }

    func testSpacedRepetitionResetsOnWrong() {
        let now = Date()
        let r = SpacedRepetition.next(currentLevel: 3, correct: false, now: now)
        XCTAssertEqual(r.level, 0)               // 間違えたら段階0へ
        XCTAssertEqual(r.nextDate, now)          // その場で復習対象になる
    }

    /// 間違えた問題はその日のうちに復習リストへ出てくる（翌日まで待たされない）
    func testWrongAnswerBecomesDueImmediately() {
        let now = Date()
        let r = SpacedRepetition.next(currentLevel: 0, correct: false, now: now)
        let item = ReviewItem(questionId: "q1", nextReviewDate: r.nextDate,
                              reviewLevel: r.level, lastResultCorrect: false)
        XCTAssertTrue(item.isDue, "間違えた問題はすぐ復習できる状態であるべき")
    }

    /// ヒントを使って正解した場合は段階を進めない（自力で解けたわけではないため）
    func testHintedCorrectKeepsLevel() {
        let plain = SpacedRepetition.next(currentLevel: 2, correct: true)
        XCTAssertEqual(plain.level, 3)

        let hinted = SpacedRepetition.next(currentLevel: 2, correct: true, usedHint: true)
        XCTAssertEqual(hinted.level, 2, "ヒントつきの正解では段階を据え置く")
    }

    // MARK: - ヒント

    private func makeQuestion(id: String = "q-hint",
                              choices: [String] = ["選択肢A", "選択肢B", "選択肢C", "選択肢D"],
                              correct: [Int] = [0],
                              beginnerNote: String? = nil,
                              service: String = "ストレージ") -> QuizQuestion {
        QuizQuestion(id: id, question: "機械学習について正しいものはどれか。",
                     choices: choices, correctAnswers: correct,
                     explanation: "解説", source: nil, wrongChoiceExplanations: [:],
                     domain: ExamDomain.allCases[0], service: service, difficulty: 2,
                     tags: ["ストレージ"], beginnerNote: beginnerNote)
    }

    func testHintUsesBeginnerNoteWhenSafe() {
        let q = makeQuestion(beginnerNote: "まずは保存する期間に注目しましょう。")
        XCTAssertEqual(HintBuilder.focusHint(for: q), "まずは保存する期間に注目しましょう。")
    }

    /// 正解をそのまま書いている補足はヒントに使わない（答えが見えてしまうため）
    func testHintDoesNotRevealAnswer() {
        let q = makeQuestion(beginnerNote: "答えは選択肢Aです。")
        let hint = HintBuilder.focusHint(for: q)
        XCTAssertFalse(hint.contains("選択肢A"))
        XCTAssertFalse(hint.isEmpty)
    }

    /// 問題ごとに書いたヒントがあれば最優先で使う
    func testHintPrefersWrittenHint() {
        let q = makeQuestion(beginnerNote: "まずは保存する期間に注目しましょう。")
        XCTAssertEqual(HintBuilder.focusHint(for: q, hints: ["q-hint": "比べる軸は速さと値段です。"]),
                       "比べる軸は速さと値段です。")
    }

    /// 「AWS Budgets」が正解なら「Budgets」だけでも答えを漏らしたとみなす
    func testRevealsAnswerChecksCoreName() {
        let q = makeQuestion(choices: ["AWS Budgets", "AWS Cost Explorer", "AWS Shield", "Amazon S3"])
        XCTAssertTrue(HintBuilder.revealsAnswer("事前通知＝Budgets。", for: q))
        XCTAssertFalse(HintBuilder.revealsAnswer("超える前に知らせる仕組みはどれか。", for: q))
        XCTAssertEqual(HintBuilder.focusHint(for: q, hints: ["q-hint": "Budgetsを選ぶ。"]).contains("Budgets"), false)
    }

    /// 理由が正解の名前を出す選択肢は、なるべく消さずに残す
    func testEliminationAvoidsReasonsThatRevealAnswer() {
        let q = QuizQuestion(id: "q-r", question: "問", choices: ["AWS Budgets", "Cost Explorer", "Shield", "S3"],
                             correctAnswers: [0], explanation: "", source: nil,
                             wrongChoiceExplanations: ["1": "過去の分析用。事前通知はBudgets。", "2": "DDoS対策。", "3": "保存用。"],
                             domain: ExamDomain.allCases[0], service: "", difficulty: 1, tags: [], beginnerNote: nil)
        let dropped = HintBuilder.eliminatedChoices(for: q)
        XCTAssertEqual(dropped, [2, 3])
        XCTAssertNil(HintBuilder.reason(for: 1, in: q))
        XCTAssertEqual(HintBuilder.reason(for: 2, in: q), "DDoS対策。")
    }

    func testHintFallsBackToTheme() {
        let q = makeQuestion(beginnerNote: nil)
        XCTAssertTrue(HintBuilder.focusHint(for: q).contains("ストレージ"))
    }

    /// しぼり込みは正解を消さず、単一選択では2択まで減らす
    func testEliminationKeepsCorrectAndLeavesTwoChoices() {
        let q = makeQuestion()
        let dropped = HintBuilder.eliminatedChoices(for: q)
        XCTAssertFalse(dropped.contains(0), "正解を消してはいけない")
        XCTAssertEqual(q.choices.count - dropped.count, 2, "単一選択は2択まで絞る")
    }

    /// 複数選択では正解をすべて残し、不正解の一部だけ消す
    func testEliminationOnMultipleSelect() {
        let q = makeQuestion(choices: ["A", "B", "C", "D", "E"], correct: [0, 1])
        let dropped = HintBuilder.eliminatedChoices(for: q)
        XCTAssertTrue(dropped.isDisjoint(with: [0, 1]))
        XCTAssertFalse(dropped.isEmpty)
        XCTAssertLessThan(dropped.count, 3)
    }

    /// 同じ問題なら何度開いても同じ選択肢が消える
    func testEliminationIsDeterministic() {
        let q = makeQuestion()
        XCTAssertEqual(HintBuilder.eliminatedChoices(for: q),
                       HintBuilder.eliminatedChoices(for: q))
    }

    /// 2択の問題では絞り込みを提示しない
    func testEliminationUnavailableForTwoChoices() {
        let q = makeQuestion(choices: ["はい", "いいえ"], correct: [0])
        XCTAssertTrue(HintBuilder.eliminatedChoices(for: q).isEmpty)
        XCTAssertFalse(HintBuilder.canEliminate(q))
    }

    func testSpacedRepetitionIntervalsAreIncreasing() {
        let intervals = (0..<SpacedRepetition.intervals.count).map { SpacedRepetition.interval(forLevel: $0) }
        for i in 1..<intervals.count {
            XCTAssertGreaterThan(intervals[i], intervals[i-1], "間隔は段階とともに広がるべき")
        }
    }

    func testSpacedRepetitionLevelCapped() {
        let r = SpacedRepetition.next(currentLevel: 99, correct: true)
        XCTAssertEqual(r.level, SpacedRepetition.intervals.count - 1)
    }

    // MARK: - 合格可能性スコア

    func testPassProbabilityZeroWhenNoStudy() {
        let input = PassProbability.Inputs(
            correctRateByDomain: [:], latestMockScaledScore: nil,
            reviewCompletionRate: 1.0, studyStreak: 0, totalAnswered: 0)
        XCTAssertEqual(PassProbability.score(input), 0)
    }

    func testPassProbabilityCappedForFewAnswers() {
        // 全分野満点でも学習量が少なければ上限で抑えられる
        let perfect = Dictionary(uniqueKeysWithValues: ExamDomain.allCases.map { ($0, 1.0) })
        let input = PassProbability.Inputs(
            correctRateByDomain: perfect, latestMockScaledScore: 1000,
            reviewCompletionRate: 1.0, studyStreak: 20, totalAnswered: 10)
        XCTAssertLessThanOrEqual(PassProbability.score(input), 35)
    }

    func testPassProbabilityHighWhenWellPrepared() {
        let good = Dictionary(uniqueKeysWithValues: ExamDomain.allCases.map { ($0, 0.85) })
        let input = PassProbability.Inputs(
            correctRateByDomain: good, latestMockScaledScore: 820,
            reviewCompletionRate: 1.0, studyStreak: 14, totalAnswered: 120)
        XCTAssertGreaterThanOrEqual(PassProbability.score(input), 70)
    }

    // MARK: - 配点の整合性

    func testDomainWeightsSumToOne() {
        let sum = ExamDomain.allCases.reduce(0.0) { $0 + $1.weight }
        XCTAssertEqual(sum, 1.0, accuracy: 0.001, "公式配点の合計は100%になるべき")
    }

    // MARK: - 収録している全資格

    /// どの資格に切り替えても、コンテンツが読めて分野・ロードマップ・重要用語が噛み合っている
    func testEveryExamLoadsConsistentContent() {
        let original = ExamContext.current
        defer { ExamContext.activate(original) }
        XCTAssertGreaterThanOrEqual(ExamContext.all.count, 9)
        for exam in ExamContext.all {
            ExamContext.activate(exam)
            let repo = ContentRepository.shared
            XCTAssertFalse(repo.questions.isEmpty, "\(exam.key): 問題が空")
            XCTAssertFalse(repo.lessons.isEmpty, "\(exam.key): レッスンが空")
            let sum = ExamDomain.allCases.reduce(0.0) { $0 + $1.weight }
            XCTAssertEqual(sum, 1.0, accuracy: 0.001, "\(exam.key): 配点の合計が100%でない")
            let domains = Set(ExamDomain.allCases.map(\.rawValue))
            XCTAssertTrue(repo.questions.allSatisfy { domains.contains($0.domain.rawValue) },
                          "\(exam.key): 分野にない domain の問題がある")
            // 範囲の小さい資格（ITIL・PMA）は6週。4〜12週の範囲ならよい
            XCTAssertTrue((4...12).contains(ExamInfo.roadmap.count), "\(exam.key): ロードマップは4〜12週（いま\(ExamInfo.roadmap.count)週）")
            XCTAssertTrue(ExamInfo.roadmap.allSatisfy { !$0.domains.isEmpty }, "\(exam.key): 分野のない週がある")
            for id in ExamInfo.keyTermIds {
                XCTAssertTrue(repo.terms.contains { $0.id == id }, "\(exam.key): 重要用語 \(id) が無い")
            }
            XCTAssertFalse(repo.buildMockExam(count: ExamInfo.mockCount).isEmpty, "\(exam.key): 模試が組めない")
        }
    }

    /// 長文の読み方の補助：全レッスンでマーカーを作れて、印を付けた言葉の文字が本文と一致する（文字を落とさない）
    func testLessonAidKeepsText() {
        let original = ExamContext.current
        defer { ExamContext.activate(original) }
        XCTAssertTrue(LessonAid.isNumeric("15"))
        XCTAssertTrue(LessonAid.isNumeric("1101"))
        XCTAssertFalse(LessonAid.isNumeric("EC2"))
        XCTAssertFalse(LessonAid.isNumeric("2の補数"))
        var marked = 0
        for exam in ExamContext.all {
            ExamContext.activate(exam)
            for lesson in ContentRepository.shared.lessons {
                let plan = LessonAid.plan(lesson)
                marked += plan.markIds.count
                for (i, s) in lesson.sections.enumerated() where s.heading != LessonText.pointsHeading {
                    let rebuilt = plan.sections[i].map { block -> String in
                        switch block {
                        case .code(let c): return c
                        case .lines(let ls): return ls.map { $0.sentences.map { $0.segs.map(\.text).joined() }.joined() }.joined()
                        }
                    }.joined()
                    let squash: (String) -> String = { $0.filter { !$0.isWhitespace && !"・●■`".contains($0) && !"python".contains($0) && !"text".contains($0) } }
                    XCTAssertEqual(squash(rebuilt), squash(s.body), "\(exam.key) \(lesson.id) 節\(i): 補助つき本文で文字が変わった")
                }
            }
        }
        XCTAssertGreaterThan(marked, 1000, "マーカーがほとんど付いていない")
    }

    /// カード（サクッと・ふつう）の補助：文字を落とさず、数字＋単位に印が付く。「1つの」のような言い回しには付けない
    func testCardAidKeepsTextAndMarksNumbers() {
        let original = ExamContext.current
        defer { ExamContext.activate(original) }
        var nums = 0
        for exam in ExamContext.all {
            ExamContext.activate(exam)
            let repo = ContentRepository.shared
            for lesson in repo.lessons {
                for u in repo.cards[lesson.id]?.units ?? [] {
                    for c in u.cards where c.t == "point" {
                        let body = c.body ?? ""
                        let blocks = LessonAid.cardBlocks(lesson, text: body)
                        let rebuilt = blocks.map { b -> String in
                            switch b {
                            case .code(let t): return t
                            case .lines(let ls): return ls.map { $0.sentences.map { $0.segs.map(\.text).joined() }.joined() }.joined()
                            }
                        }.joined()
                        let squash: (String) -> String = { $0.filter { !$0.isWhitespace && !"・●■`".contains($0) && !"python".contains($0) && !"text".contains($0) } }
                        XCTAssertEqual(squash(rebuilt), squash(body), "\(exam.key) \(lesson.id): カードの補助で文字が変わった")
                        for case .lines(let ls) in blocks {
                            for l in ls { for s in l.sentences { for g in s.segs where g.kind == .num {
                                nums += 1
                                XCTAssertFalse(LessonAid.numSkip.contains(g.text), "\(g.text) に印が付いた")
                            } } }
                        }
                    }
                }
            }
        }
        XCTAssertGreaterThan(nums, 300, "数字の印がほとんど付いていない")
    }

    /// 選択肢の書き方だけで答えが分かる問題を入れない（2026-12-11：誤答に「（誤った説明）」「（CAFの観点の一つ）」が付いていた）
    func testChoicesDoNotRevealAnswer() {
        let original = ExamContext.current
        defer { ExamContext.activate(original) }
        let giveaways = ["誤った説明", "正しい説明", "誤った考え方", "正しい特徴", "観点の一つ）", "柱の一つ）", "の一つ）"]
        for exam in ExamContext.all {
            ExamContext.activate(exam)
            for q in ContentRepository.shared.questions {
                for choice in q.choices {
                    for word in giveaways {
                        XCTAssertFalse(choice.contains(word), "\(exam.key) \(q.id): 選択肢に正誤の手がかり「\(word)」: \(choice)")
                    }
                    XCTAssertFalse(choice.contains("◎"), "\(exam.key) \(q.id): 選択肢に正解の目印◎")
                }
            }
        }
    }

    /// 他の資格の分野名は、いまの資格の分野として扱わない（進捗が混ざらない）
    func testDomainFromAnotherExamIsRejected() {
        let original = ExamContext.current
        defer { ExamContext.activate(original) }
        let itp = ExamContext.all.first { $0.key == "itp" }!
        ExamContext.activate(itp)
        XCTAssertNotNil(ExamDomain(rawValue: "strategyCorp"))
        XCTAssertNil(ExamDomain(rawValue: "cloudConcepts"), "AWSの分野はITパスポートでは無効")
    }

    // MARK: - 学習プラン

    func testRoadmapMatchesPlanDuration() {
        for plan in StudyPlanType.allCases {
            let roadmap = PlanFactory.roadmap(for: plan)
            XCTAssertEqual(roadmap.count, plan.durationWeeks)
            XCTAssertEqual(roadmap.first?.week, 1)
            XCTAssertEqual(roadmap.last?.week, plan.durationWeeks)
        }
    }

    func testCurrentWeekClampsWithinPlan() {
        let start = Calendar.current.date(byAdding: .day, value: -200, to: .now)!
        let week = PlanFactory.currentWeek(startedAt: start, plan: .standard8)
        XCTAssertLessThanOrEqual(week, 8)
        XCTAssertGreaterThanOrEqual(week, 1)
    }

    // MARK: - 学習カレンダー

    func testStudyLevelThresholds() {
        let day = Calendar.current.startOfDay(for: .now)
        func level(_ q: Int, lessons: Int = 0) -> Int {
            var r = DailyStudyRecord(day: day); r.questions = q; r.lessonsCompleted = lessons
            return r.level
        }
        XCTAssertEqual(level(0), 0)
        XCTAssertEqual(level(1), 1)
        XCTAssertEqual(level(9), 1)
        XCTAssertEqual(level(10), 2)
        XCTAssertEqual(level(30), 3)
        XCTAssertEqual(level(60), 4)
        XCTAssertEqual(level(0, lessons: 2), 2)   // レッスン1つ＝5問分
    }

    func testEstimateMinutesIgnoresLongBreaks() {
        let t0 = Date(timeIntervalSince1970: 0)
        XCTAssertEqual(DailyStudyRecord.estimateMinutes([]), 0)
        XCTAssertEqual(DailyStudyRecord.estimateMinutes([t0]), 1)
        // 1分おきに5問 → 30秒 + 4分 ≒ 5分
        let steady = (0..<5).map { t0.addingTimeInterval(Double($0) * 60) }
        XCTAssertEqual(DailyStudyRecord.estimateMinutes(steady), 5)
        // 2時間空いても休憩とみなし、空白は数えない
        let withBreak = [t0, t0.addingTimeInterval(60), t0.addingTimeInterval(7200)]
        XCTAssertEqual(DailyStudyRecord.estimateMinutes(withBreak), 2)
    }

    func testStudyRecordCSVFillsGapsAndHasHeader() throws {
        let cal = Calendar.current
        let today = cal.startOfDay(for: .now)
        let twoDaysAgo = cal.date(byAdding: .day, value: -2, to: today)!
        var r = DailyStudyRecord(day: twoDaysAgo); r.questions = 4; r.correct = 3
        let url = try StudyRecordCSV.write(records: [twoDaysAgo: r])
        let data = try Data(contentsOf: url)
        XCTAssertEqual(Array(data.prefix(3)), [0xEF, 0xBB, 0xBF])   // Excel用のBOM（文字列に読むと自動で除かれる）
        let text = String(decoding: data.dropFirst(3), as: UTF8.self)
        let lines = text.components(separatedBy: "\r\n").filter { !$0.isEmpty }
        XCTAssertTrue(lines[0].hasPrefix("日付,"))
        XCTAssertEqual(lines.count, 4)               // 見出し＋3日分（学習しなかった日も入る）
        XCTAssertTrue(lines[1].contains(",4,3,75,"))  // 4問中3問正解＝75%
    }

    // MARK: - 連続学習・全資格の合算

    func testStreakCountsFromYesterdayWhenTodayIsEmpty() {
        let cal = Calendar.current
        let today = cal.startOfDay(for: .now)
        let d = { (n: Int) in cal.date(byAdding: .day, value: -n, to: today)! }
        XCTAssertEqual(StudyStreak.count(days: [d(1), d(2), d(3)]), 3)       // 今日まだでも途切れない
        XCTAssertEqual(StudyStreak.count(days: [today, d(1), d(3)]), 3)      // 1日だけの休みは休息日（日数には数えない）
        XCTAssertEqual(StudyStreak.walk(days: [today, d(1), d(3)]).rests, [d(2)])
        XCTAssertEqual(StudyStreak.count(days: [today, d(3)]), 1)            // 2日続けて休むと切れる
        XCTAssertEqual(StudyStreak.count(days: [d(2), d(3)]), 2)             // 昨日が休息日なら今日まだでも続いている
        XCTAssertEqual(StudyStreak.count(days: [d(3), d(4)]), 0)             // 昨日も一昨日もしていなければ0
        XCTAssertEqual(StudyStreak.count(days: []), 0)
        // 休息日は7日に1日まで：d(2)とd(5)の2回休むと、2回目で切れる
        XCTAssertEqual(StudyStreak.count(days: [today, d(1), d(3), d(4), d(6)]), 4)
        // 8日空ければもう一度使える
        XCTAssertEqual(StudyStreak.count(days: Set([0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 12].map(d))), 11)
    }

    func testLongestStreak() {
        let cal = Calendar.current
        let today = cal.startOfDay(for: .now)
        let d = { (n: Int) in cal.date(byAdding: .day, value: -n, to: today)! }
        XCTAssertEqual(StudyStreak.longest(days: [d(10), d(9), d(8), d(7), d(2), d(1)]), 4)
        XCTAssertEqual(StudyStreak.longest(days: [d(10), d(9), d(7), d(6)]), 4)   // 1日の休息日をはさんでも続く
        XCTAssertEqual(StudyStreak.longest(days: []), 0)
    }

    func testMergeAddsSameDayAcrossExams() {
        let day = Calendar.current.startOfDay(for: .now)
        var a = DailyStudyRecord(day: day); a.questions = 5; a.correct = 4; a.estimatedMinutes = 6
        var b = DailyStudyRecord(day: day); b.questions = 3; b.correct = 1; b.lessonsCompleted = 1; b.estimatedMinutes = 4
        let merged = AllExamsActivity.merge([[day: a], [day: b]])
        XCTAssertEqual(merged[day]?.questions, 8)
        XCTAssertEqual(merged[day]?.correct, 5)
        XCTAssertEqual(merged[day]?.lessonsCompleted, 1)
        XCTAssertEqual(merged[day]?.estimatedMinutes, 10)
        XCTAssertEqual(merged[day]?.level, 2)        // 8問＋レッスン1(=5問分)＝13点
    }

    // MARK: - 途中セッションの保存

    func testQuizSessionRoundTripAndClearWhenFinished() {
        let defaults = UserDefaults(suiteName: "QuizSessionTest-\(UUID().uuidString)")!
        var s = QuizSession(title: "復習 5問", questionIds: ["a", "b", "c"], index: 1,
                            selectedByIndex: [0: [2], 1: [0, 3]], submittedIndices: [0],
                            resultByIndex: [0: true], hintLevelByIndex: [1: 2], hintTextByIndex: [1: "着眼点"],
                            eliminatedByIndex: [1: [1]], hintUsedIndices: [1], savedAt: .now)
        XCTAssertEqual(s.remaining, 2)
        QuizSessionStore.save(s, examKey: "itp", defaults: defaults)
        XCTAssertEqual(QuizSessionStore.load(examKey: "itp", defaults: defaults), s)
        XCTAssertNil(QuizSessionStore.load(examKey: "fe", defaults: defaults))      // 資格ごとに別
        // 全問答え合わせ済みのものは読み込まず、消す
        s.submittedIndices = [0, 1, 2]
        QuizSessionStore.save(s, examKey: "itp", defaults: defaults)
        XCTAssertNil(QuizSessionStore.load(examKey: "itp", defaults: defaults))
        XCTAssertNil(defaults.data(forKey: "quizSession.itp"))
    }

    // MARK: - 聞き流し

    func testListeningScriptReadsAnswerContentAndShortExplanation() {
        let q = QuizQuestion(id: "t1", question: "PDCAのCは何ですか。", choices: ["計画", "評価", "実行", "改善"],
                             correctAnswers: [1], explanation: "Cは評価です。Checkの略です。3文目は読みません。",
                             source: nil, wrongChoiceExplanations: [:], domain: ExamDomain.allCases[0],
                             service: "", difficulty: 1, tags: [], beginnerNote: nil)
        let p = ListeningScript.parts(for: q, readChoices: true, number: 1)
        XCTAssertEqual(p.question, "では、第1問。PDCAのCは何ですか。")
        XCTAssertEqual(p.choices, ["1つ目、計画。", "2つ目、評価。", "3つ目、実行。", "4つ目、改善。"])
        XCTAssertEqual(p.answer, "正解は、2番の、評価、です。")      // 番号だけでなく中身まで読む
        XCTAssertEqual(p.explanation, "Cは評価です。Checkの略です。")  // 解説は2文まで
        XCTAssertTrue(ListeningScript.parts(for: q, readChoices: false).choices.isEmpty)
        XCTAssertEqual(ListeningScript.parts(for: q, readChoices: false, number: 2).question, "第2問。PDCAのCは何ですか。")
    }

    @MainActor
    func testListenableExcludesVisualAndMultilineCode() {
        func make(_ text: String) -> QuizQuestion {
            QuizQuestion(id: "l", question: text, choices: ["a", "b"], correctAnswers: [0], explanation: "x",
                         source: nil, wrongChoiceExplanations: [:], domain: ExamDomain.allCases[0],
                         service: "", difficulty: 1, tags: [], beginnerNote: nil)
        }
        XCTAssertTrue(ListeningCatalog.isListenable(make("PDCAのCは何ですか。")))
        XCTAssertTrue(ListeningCatalog.isListenable(make("次のコードの結果はどれか。\nMsgBox 1 + 2")))   // 2行までは聞ける
        XCTAssertFalse(ListeningCatalog.isListenable(make("次のコードの結果はどれか。\nFor i = 1 To 3\nNext i")))
        XCTAssertFalse(ListeningCatalog.isListenable(make("次の図の構成で正しいものはどれか。")))
        XCTAssertFalse(ListeningCatalog.isListenable(make(String(repeating: "あ", count: 221))))
    }

    func testVoiceClipsURLAndIndexDecoding() {
        XCTAssertEqual(VoiceClips.url(exam: "fe", id: "b-th1-01", part: .question).absoluteString,
                       "https://shikakunote-audio.beqd1106.workers.dev/fe/b-th1-01_q.mp3")
        XCTAssertEqual(VoiceClips.url(exam: "aws", id: "q-cc-001", part: .answer).lastPathComponent, "q-cc-001_a.mp3")
        let idx = VoiceClips.decode(Data(#"{"fe":["a","b"],"aws":[]}"#.utf8))
        XCTAssertEqual(idx?["fe"], ["a", "b"])
        XCTAssertEqual(idx?["aws"], [])
        XCTAssertNil(VoiceClips.decode(Data("not json".utf8)))      // 形が違えば使わない
        XCTAssertNotNil(Bundle.main.url(forResource: "silence_12s", withExtension: "m4a"))  // 考える間に使う無音
    }

    func testListeningProgressRoundTrip() {
        let defaults = UserDefaults(suiteName: "ListeningTest-\(UUID().uuidString)")!
        var p = ListeningProgress()
        p.completedChapterIds = ["a-1"]; p.heardIds = ["q1"]; p.lastChapterId = "a-2"; p.lastIndex = 3
        p.save(examKey: "itp", defaults: defaults)
        XCTAssertEqual(ListeningProgress.load(examKey: "itp", defaults: defaults), p)
        XCTAssertEqual(ListeningProgress.load(examKey: "fe", defaults: defaults), ListeningProgress())
    }

    // MARK: - 学習リマインド

    private func jstCal() -> Calendar { var c = Calendar(identifier: .gregorian); c.timeZone = TimeZone(identifier: "Asia/Tokyo")!; return c }
    private func at(_ cal: Calendar, _ d: Int, _ h: Int, _ m: Int = 0) -> Date {
        cal.date(from: DateComponents(year: 2026, month: 11, day: d, hour: h, minute: m))!
    }

    func testReminderIncludesTodayWhenNotStudiedAndBeforeTime() {
        let cal = jstCal()
        let dates = StudyReminder.fireDates(now: at(cal, 11, 9), hour: 20, minute: 0, studiedToday: false, days: 7, calendar: cal)
        XCTAssertEqual(dates.count, 7)
        XCTAssertEqual(dates.first, at(cal, 11, 20))
    }

    func testReminderSkipsTodayWhenAlreadyStudied() {
        let cal = jstCal()
        let dates = StudyReminder.fireDates(now: at(cal, 11, 9), hour: 20, minute: 0, studiedToday: true, days: 7, calendar: cal)
        XCTAssertEqual(dates.count, 6)
        XCTAssertEqual(dates.first, at(cal, 12, 20))   // 学習済みの日は鳴らさない
    }

    func testReminderSkipsTodayWhenTimeHasPassed() {
        let cal = jstCal()
        let dates = StudyReminder.fireDates(now: at(cal, 11, 21), hour: 20, minute: 0, studiedToday: false, days: 7, calendar: cal)
        XCTAssertEqual(dates.first, at(cal, 12, 20))
        XCTAssertEqual(StudyReminder.identifier(for: at(cal, 12, 20), calendar: cal), "study.reminder.2026-11-12")
    }

    // MARK: - 要確認の印

    func testQuestionFlagsToggleAndReport() {
        let defaults = UserDefaults(suiteName: "FlagTest-\(UUID().uuidString)")!
        XCTAssertTrue(QuestionFlags.toggle("q1", examKey: "itp", defaults: defaults))
        XCTAssertTrue(QuestionFlags.contains("q1", examKey: "itp", defaults: defaults))
        XCTAssertFalse(QuestionFlags.contains("q1", examKey: "fe", defaults: defaults))   // 資格ごとに分かれる
        XCTAssertFalse(QuestionFlags.toggle("q1", examKey: "itp", defaults: defaults))
        XCTAssertTrue(QuestionFlags.ids(examKey: "itp", defaults: defaults).isEmpty)
        let q = QuizQuestion(id: "q9", question: "テスト問題です", choices: ["a", "b"], correctAnswers: [0],
                             explanation: "", source: nil, wrongChoiceExplanations: [:], domain: ExamDomain.allCases[0],
                             service: "", difficulty: 1, tags: [], beginnerNote: nil)
        let text = QuestionFlags.reportText(examName: "ITパスポート", questions: [q])
        XCTAssertTrue(text.contains("q9：テスト問題です"))
        XCTAssertTrue(text.contains("ITパスポート・1問"))
    }

    // MARK: - 空の画面の文言

    func testEmptyCopyDependsOnEntry() {
        XCTAssertEqual(QuizPlayerView.emptyCopy(for: "復習 3問").title, "いま復習する問題はありません")
        XCTAssertEqual(QuizPlayerView.emptyCopy(for: "お気に入り").title, "お気に入りはまだありません")
        XCTAssertEqual(QuizPlayerView.emptyCopy(for: "分野別").title, "問題がありません")
    }

    // MARK: - 聞き流しの考える間

    func testThinkPauseFollowsMastery() {
        XCTAssertEqual(ListeningScript.thinkPause(base: 3, mastery: .new), 3)
        XCTAssertEqual(ListeningScript.thinkPause(base: 3, mastery: .weak), 4.5)
        XCTAssertEqual(ListeningScript.thinkPause(base: 3, mastery: .solid), 1.5)
        XCTAssertEqual(ListeningScript.thinkPause(base: 10, mastery: .weak), 13)   // 長くなりすぎない
        XCTAssertEqual(ListeningScript.thinkPause(base: 1, mastery: .solid), 1)    // 1秒より短くしない
        XCTAssertEqual(ListeningScript.thinkPause(base: 0, mastery: .weak), 0)     // 聞くだけはそのまま
    }

    // MARK: - カード教材

    /// カード教材の問題IDはすべて実在し、どの区切りにも読むカードがある（全資格）
    func testCardLessonsReferToRealQuestions() {
        let original = ExamContext.current
        defer { ExamContext.activate(original) }
        var total = 0
        for exam in ExamContext.all {
            ExamContext.activate(exam)
            let repo = ContentRepository.shared
            let lessonIds = Set(repo.lessons.map(\.id))
            for (lid, c) in repo.cards {
                total += 1
                XCTAssertTrue(lessonIds.contains(lid), "\(exam.key): カードのレッスン \(lid) が無い")
                XCTAssertFalse(c.units.isEmpty, "\(exam.key)/\(lid): 区切りが空")
                for u in c.units {
                    XCTAssertFalse(u.points.isEmpty, "\(exam.key)/\(lid): 区切り「\(u.title)」に読むカードが無い")
                    XCTAssertTrue(u.cards.allSatisfy { $0.t == "point" || $0.t == "quiz" }, "\(exam.key)/\(lid): 不明なカード")
                    for q in u.quizIds {
                        XCTAssertNotNil(repo.question(id: q), "\(exam.key)/\(lid): 問題 \(q) が無い")
                    }
                    XCTAssertGreaterThanOrEqual(u.minutes, 1)
                }
            }
        }
        XCTAssertGreaterThan(total, 0, "カード教材が1本も読めていない")
    }

    /// 教材やヒントを見て「初めて」正解した問題も、復習リストに入る（自力の正解とは区別する）
    @MainActor
    func testPeekedFirstCorrectGoesToReview() throws {
        let container = try ModelContainer(
            for: UserProfile.self, AnswerRecord.self, ReviewItem.self, QuestionMeta.self,
            MockExamResult.self, LessonProgress.self, StudyDayLog.self,
            configurations: ModelConfiguration(isStoredInMemoryOnly: true))
        let store = StudyStore(context: container.mainContext)
        let peeked = makeQuestion(id: "q-peek")
        let plain = makeQuestion(id: "q-plain")
        store.recordAnswer(question: peeked, correct: true, usedHint: true)
        store.recordAnswer(question: plain, correct: true, usedHint: false)
        let items = try container.mainContext.fetch(FetchDescriptor<ReviewItem>())
        XCTAssertEqual(Set(items.map(\.questionId)), ["q-peek"], "見て正解は復習に入り、自力の正解は入らない")
        XCTAssertEqual(items.first?.reviewLevel, 0)
        XCTAssertGreaterThan(items.first?.nextReviewDate ?? .distantPast, Date(), "見て正解は明日以降に出す")
    }
}
