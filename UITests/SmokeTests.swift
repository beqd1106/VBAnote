import XCTest

/// 初めて使う人と同じ道をたどって、主な画面で「押しても反応しない」「落ちる」が無いかを確かめる。
/// TestFlight 版と同じ iOS 26 SDK（ui-check.yml）で回す。各段階でスクショを添付する。
final class SmokeTests: XCTestCase {
    private var app: XCUIApplication!

    override func setUp() {
        continueAfterFailure = false
    }

    private func launchFresh() {
        app = XCUIApplication()
        // 引数ドメインで「未選択」にする（-ScreenshotSeed は付けない＝本物の初回と同じ）
        app.launchArguments += ["-selectedExamKey", "none"]
        app.launch()
    }

    private func shot(_ name: String) {
        let a = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
        a.name = name; a.lifetime = .keepAlways
        add(a)
    }

    /// 要素が出るまで待ってタップ。出なければスクショを残して失敗させる。
    private func tapWhenReady(_ el: XCUIElement, _ what: String, timeout: TimeInterval = 10,
                              file: StaticString = #filePath, line: UInt = #line) {
        if !el.waitForExistence(timeout: timeout) {
            // 画面の下にあるかもしれないので少しスクロールしてもう一度
            app.swipeUp()
            if !el.waitForExistence(timeout: 3) {
                shot("missing_\(what)")
                XCTFail("見つからない: \(what)", file: file, line: line)
                return
            }
        }
        el.tap()
    }

    /// タップ後に次の画面が出るか（出なければ「反応しない」）
    private func expect(_ el: XCUIElement, _ what: String, timeout: TimeInterval = 10,
                        file: StaticString = #filePath, line: UInt = #line) {
        if !el.waitForExistence(timeout: timeout) {
            shot("noresponse_\(what)")
            XCTFail("反応しない（次の画面が出ない）: \(what)", file: file, line: line)
        }
    }

    private func tab(_ label: String) {
        tapWhenReady(app.tabBars.buttons[label], "tab_\(label)")
    }

    /// 1. 資格選択（先頭）→ オンボーディング → ホーム → 各タブ
    func test1_FirstRunFlow() {
        continueAfterFailure = true
        launchFresh()
        let itp = app.buttons["exam_itp"]
        expect(itp, "資格選択画面")
        shot("01_picker")
        itp.tap()
        expect(app.buttons["はじめる"], "資格カードのタップ（itp）")
        shot("02_welcome")

        app.buttons["はじめる"].tap()
        tapWhenReady(app.buttons["次へ"], "次へ")
        tapWhenReady(app.buttons["プランを見る"], "プランを見る")
        tapWhenReady(app.buttons["このプランで始める"], "このプランで始める")
        expect(app.tabBars.firstMatch, "オンボーディング完了→ホーム")
        shot("03_home")

        // ホーム：資格切り替えシート
        let sw = app.buttons["資格を切り替える"]
        if sw.waitForExistence(timeout: 5) {
            sw.tap(); sleep(1); shot("04_switcher")
            let close = app.buttons["閉じる"]
            if close.waitForExistence(timeout: 5) { close.tap() } else { app.swipeDown() }
        }

        // ホーム：続きから学習 → レッスン → カード教材（サクッと）
        let cont = app.buttons.matching(NSPredicate(format: "label BEGINSWITH '次の' OR label CONTAINS 'レッスンを読む' OR label CONTAINS '続きから学習'")).firstMatch
        tapWhenReady(cont, "次のレッスンカード")
        expect(app.buttons["lessonMode-card"], "次のレッスン→レッスン画面")
        shot("05_lesson")
        app.buttons["lessonMode-card"].tap()
        tapWhenReady(app.buttons["cardStart"], "カード教材を始める")
        expect(app.buttons["cardNext"], "カード教材→1枚目")
        app.buttons["cardNext"].tap(); sleep(1)
        shot("05b_card")
        tapWhenReady(app.buttons["cardBook"], "カード中の教材ボタン")
        sleep(1); shot("05c_book")
        // 戻れるところまで戻る
        for _ in 0..<4 {
            let close = app.buttons["カードに戻る"]
            // 画面が切り替わる途中だと exists のあとに消えることがある（12/9 CIで発生）→押せる状態か確かめてから
            if close.waitForExistence(timeout: 1) && close.isHittable { close.tap(); sleep(1); continue }
            if app.navigationBars.buttons.firstMatch.exists { app.navigationBars.buttons.firstMatch.tap() } else { app.swipeDown() }
            sleep(1)
        }
        tab("ホーム"); sleep(1)

        // ホーム：学習の記録カード → 学習カレンダー
        let rec = app.buttons.matching(NSPredicate(format: "label BEGINSWITH '学習の記録'")).firstMatch
        tapWhenReady(rec, "学習の記録カード")
        expect(app.navigationBars["学習カレンダー"], "学習の記録カード→カレンダー")
        // 右上の書き出しメニュー（画像・CSV）が出るか
        let export = app.buttons["calendarExport"]
        if export.waitForExistence(timeout: 5) {
            export.tap()
            expect(app.buttons.matching(NSPredicate(format: "label BEGINSWITH 'CSVで書き出す'")).firstMatch, "書き出しメニュー")
            shot("05c2_export_menu")
            app.swipeDown(); sleep(1)
            if app.buttons.matching(NSPredicate(format: "label BEGINSWITH 'CSVで書き出す'")).firstMatch.exists { app.tap() }
        } else {
            XCTFail("カレンダーに書き出しボタンがない")
        }
        app.navigationBars.buttons.firstMatch.tap(); sleep(1)

        // ホーム：聞き流し
        let listen = app.staticTexts["聞き流し"].firstMatch
        tapWhenReady(listen, "聞き流し")
        expect(app.navigationBars["聞き流し"], "聞き流し→一覧")
        shot("05d_listening")
        app.navigationBars.buttons.firstMatch.tap(); sleep(1)

        // 学ぶ
        tab("学ぶ"); sleep(1); shot("05e_learn")
        // 演習：分野を開いて1問答える
        tab("演習"); sleep(1); shot("06_practice")
        let domain = app.staticTexts["企業活動と法務"]
        if domain.waitForExistence(timeout: 5) {
            domain.tap()
            let choice = app.buttons["choice_1"]
            expect(choice, "演習の分野タップ→問題")
            choice.tap()
            tapWhenReady(app.buttons["答え合わせ"], "答え合わせ")
            sleep(1); shot("07_answer")
            app.navigationBars.buttons.firstMatch.tap()
        }
        tab("分析"); sleep(1); shot("08_analysis")
        tab("設定"); sleep(1); shot("09_settings")
        tab("ホーム"); sleep(1)
        XCTAssertEqual(app.state, .runningForeground, "途中でアプリが落ちた")
    }

    /// 2. 一覧の下の方（スクロールが要る）の資格カードも押せるか
    func test2_PickerBottomCards() {
        launchFresh()
        expect(app.buttons["exam_itp"], "資格選択画面")
        let last = app.buttons["exam_dify"]
        var tries = 0
        while !last.isHittable && tries < 6 { app.swipeUp(); tries += 1 }
        shot("10_picker_bottom")
        last.tap()
        expect(app.buttons["はじめる"], "資格カードのタップ（dify・スクロール後）")
        shot("11_dify_welcome")
    }

    /// 3. 全資格：カードを押すと開けるか（データ読み込みで落ちる資格が無いか）
    func test3_EveryExamOpens() {
        for key in ["itp", "fe", "aws", "saa", "python", "az900", "itil", "aip", "g", "mos", "vba", "wia", "pmos", "pma", "dify", "bizlaw", "sg"] {
            launchFresh()
            expect(app.buttons["exam_itp"], "資格選択画面")
            let card = app.buttons["exam_\(key)"]
            var tries = 0
            while !(card.exists && card.isHittable) && tries < 6 { app.swipeUp(); tries += 1 }
            card.tap()
            // 初回は「はじめる」、前のテストで初回設定済みの資格はホームに直接入る
            let ok = app.buttons["はじめる"].waitForExistence(timeout: 10) || app.tabBars.firstMatch.exists
            if !ok { shot("noresponse_\(key)") }
            XCTAssertTrue(ok, "反応しない（次の画面が出ない）: 資格カードのタップ（\(key)）")
            app.terminate()
        }
    }
}
