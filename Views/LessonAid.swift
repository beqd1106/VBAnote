import SwiftUI

// MARK: - 長文の読み方の補助（Web版 app.js の lessonAid* と同じ規則）
//
// マーカー：そのレッスンの問題で答えになる言葉（試験に出る言葉）に蛍光ペン。押すと説明。
// かくして覚える：その言葉を赤シートのように隠し、押すとめくれる。
// 用語：用語集の言葉に下線（押すと説明）。まちがえやすい所：該当の文にオレンジの点線。
// レッスン画面だけで使う。問題の途中で開く教材シートでは使わない（答える前に答えが分かってしまうため）。

enum LessonAidMode: String, CaseIterable, Identifiable {
    case mark, hide, plain
    static let key = "lessonAid"
    var id: String { rawValue }
    var title: String {
        switch self {
        case .mark: return "マーカー"
        case .hide: return "かくして覚える"
        case .plain: return "なし"
        }
    }
}

enum LessonAid {
    /// まちがえやすい所を書いた文（Web版 CAUTION_RE と同じ）
    static let cautionWords = ["注意", "混同", "取り違え", "間違え", "まちがえ", "誤り", "としない", "ではありません", "ではない", "ひっかけ", "紛らわしい", "逆です", "ではなく"]

    enum Kind: Hashable { case plain, key(String), term(Int), num }
    struct Seg: Hashable { let text: String; let kind: Kind }
    struct Sentence: Hashable { let segs: [Seg]; let caution: Bool }
    struct Line: Hashable { let bullet: Bool; let sentences: [Sentence] }
    enum Block: Hashable { case lines([Line]), code(String) }

    /// レッスンの言葉の辞書（長文とカードで共用）
    struct Lexicon {
        let keys: [String: Int]
        let hot: Set<String>
        let pointDesc: [String: String]
        let cands: [(w: String, kind: Kind)]
    }

    struct Plan {
        /// 言葉 → このレッスンの問題で答えになる数
        let keys: [String: Int]
        /// よく出る言葉（答えになる回数が上位4分の1、かつ3問以上）
        let hot: Set<String>
        /// 言葉 → 出題ポイントの説明
        let pointDesc: [String: String]
        /// 節ごとの本文（出題ポイントの節は空）
        let sections: [[Block]]
        /// 印を付けた言葉の一覧（かくす数を数える用）。"節番号|言葉"
        let markIds: [String]
    }

    private static var cache: [String: Plan] = [:]
    private static var lexCache: [String: Lexicon] = [:]
    private static var cardCache: [String: [Block]] = [:]

    static func lexicon(_ lesson: Lesson) -> Lexicon {
        let repo = ContentRepository.shared
        let cacheKey = ExamContext.current.key + "|" + lesson.id
        if let l = lexCache[cacheKey] { return l }
        var keys: [String: Int] = [:]
        let ids = (lesson.basicQuizIds ?? []) + lesson.quizIds + (lesson.drillQuizIds ?? []) + (lesson.challengeQuizIds ?? [])
        for id in ids {
            guard let q = repo.question(id: id), let k = LessonText.answerKey(q), k.count <= 24, !isNumeric(k) else { continue }
            keys[k, default: 0] += 1
        }
        var pointDesc: [String: String] = [:]
        for s in lesson.sections where s.heading == LessonText.pointsHeading {
            for p in LessonText.points(s.body) where !p.key.isEmpty { pointDesc[p.key] = p.desc }
        }
        // 長い語を先に（「Amazon EC2」を「EC2」より先に拾う）
        var cands: [(w: String, kind: Kind)] = keys.keys.map { ($0, .key($0)) }
        for (gi, e) in repo.glossary.enumerated() where e.term.count >= 2 && keys[e.term] == nil {
            cands.append((e.term, .term(gi)))
        }
        cands.sort { $0.w.count > $1.w.count }
        let counts = keys.values.sorted(by: >)
        let hotMin = max(3, counts.isEmpty ? Int.max : counts[counts.count / 4])
        let lex = Lexicon(keys: keys, hot: Set(keys.filter { $0.value >= hotMin }.map(\.key)), pointDesc: pointDesc, cands: cands)
        lexCache[cacheKey] = lex
        return lex
    }

    /// 本文（改行・箇条書き・コードを含む）を印つきのブロックにする。used：この範囲ですでに印を付けた言葉
    static func blocks(_ body: String, lex: Lexicon, used: inout Set<String>) -> [Block] {
        GlossaryText.splitCode(body).map { part in
            if part.isCode { return .code(part.text) }
            let lines = part.text.split(separator: "\n").map(String.init).filter { !$0.trimmingCharacters(in: .whitespaces).isEmpty }
            return .lines(lines.map { raw in
                var t = raw
                let bullet = t.hasPrefix("・") || t.hasPrefix("●") || t.hasPrefix("■")
                if bullet { t = String(t.dropFirst()).trimmingCharacters(in: .whitespaces) }
                let sentences = splitSentences(t).map { sent in
                    Sentence(segs: mark(sent, cands: lex.cands, used: &used), caution: cautionWords.contains { sent.contains($0) })
                }
                return Line(bullet: bullet, sentences: sentences)
            })
        }
    }

    /// カード1枚の本文（サクッと・ふつう）
    static func cardBlocks(_ lesson: Lesson, text: String) -> [Block] {
        let k = ExamContext.current.key + "|" + lesson.id + "|" + text
        if let b = cardCache[k] { return b }
        var used = Set<String>()
        let b = blocks(text, lex: lexicon(lesson), used: &used)
        cardCache[k] = b
        return b
    }

    /// かくす言葉の id（範囲｜言葉）。数字は同じ値が何度も出るので位置を付ける
    static func hideIds(_ blocks: [Block], scope: String) -> [String] {
        var ids: [String] = []
        for (bi, b) in blocks.enumerated() {
            guard case .lines(let ls) = b else { continue }
            for (li, l) in ls.enumerated() {
                for (si, s) in l.sentences.enumerated() {
                    for (gi, g) in s.segs.enumerated() {
                        switch g.kind {
                        case .key(let k): ids.append("\(scope)|\(k)")
                        case .num: ids.append("\(scope)|#\(bi).\(li).\(si).\(gi)")
                        default: break
                        }
                    }
                }
            }
        }
        return ids
    }

    static func plan(_ lesson: Lesson) -> Plan {
        let cacheKey = ExamContext.current.key + "|" + lesson.id
        if let p = cache[cacheKey] { return p }
        let lex = lexicon(lesson)
        var markIds: [String] = []
        let sections: [[Block]] = lesson.sections.enumerated().map { si, s in
            guard s.heading != LessonText.pointsHeading else { return [] }
            var used = Set<String>()
            let b = blocks(s.body, lex: lex, used: &used)
            markIds += hideIds(b, scope: "\(si)")
            return b
        }
        let p = Plan(keys: lex.keys, hot: lex.hot, pointDesc: lex.pointDesc, sections: sections, markIds: markIds)
        cache[cacheKey] = p
        return p
    }

    /// 数字だけの答え（計算問題の答え「15」「1101」など）は言葉ではないので印を付けない
    static func isNumeric(_ k: String) -> Bool {
        let allowed = Set("0123456789０１２３４５６７８９ .,+-−×÷=%％()（）／/:：")
        return k.contains { $0.isNumber } && k.allSatisfy { allowed.contains($0) }
    }

    static func splitSentences(_ t: String) -> [String] {
        var out: [String] = [], cur = ""
        for c in t { cur.append(c); if c == "。" { out.append(cur); cur = "" } }
        if !cur.isEmpty { out.append(cur) }
        return out
    }

    /// 1つの文の中で、まだ印を付けていない言葉の最初の出現に印を付ける（1節に1回だけ）
    private static func mark(_ text: String, cands: [(w: String, kind: Kind)], used: inout Set<String>) -> [Seg] {
        let chars = Array(text)
        var spans: [(at: Int, end: Int, kind: Kind)] = []
        func ascii(_ c: Character?) -> Bool { guard let c else { return false }; return c.isASCII && (c.isLetter || c.isNumber) }
        for c in cands where !used.contains(c.w) {
            let key = Array(c.w)
            guard key.count <= chars.count else { continue }
            var i = 0
            while i + key.count <= chars.count {
                if Array(chars[i..<i + key.count]) == key {
                    let end = i + key.count
                    let bad = (ascii(key.first) && i > 0 && ascii(chars[i - 1])) || (ascii(key.last) && end < chars.count && ascii(chars[end]))
                    if !bad && !spans.contains(where: { i < $0.end && end > $0.at }) {
                        spans.append((i, end, c.kind)); used.insert(c.w); break
                    }
                }
                i += 1
            }
        }
        // 試験で問われやすい「数字＋単位」（Web版 NUM_RE と同じ）
        let ns = text as NSString
        for m in numRegex.matches(in: text, range: NSRange(location: 0, length: ns.length)) {
            guard let r = Range(m.range, in: text) else { continue }
            let w = text[r].filter { !$0.isWhitespace }
            if numSkip.contains(String(w)) { continue }
            let at = text.distance(from: text.startIndex, to: r.lowerBound), end = text.distance(from: text.startIndex, to: r.upperBound)
            if !spans.contains(where: { at < $0.end && end > $0.at }) { spans.append((at, end, .num)) }
        }
        spans.sort { $0.at < $1.at }
        var segs: [Seg] = [], p = 0
        for s in spans {
            if s.at > p { segs.append(Seg(text: String(chars[p..<s.at]), kind: .plain)) }
            segs.append(Seg(text: String(chars[s.at..<s.end]), kind: s.kind))
            p = s.end
        }
        if p < chars.count { segs.append(Seg(text: String(chars[p...]), kind: .plain)) }
        return segs
    }

    static let numRegex = try! NSRegularExpression(pattern: "(?<![A-Za-z0-9.,])(?:\\d{1,3}(?:,\\d{3})+|\\d+(?:\\.\\d+)?)\\s*(?:%|％|か月|ヶ月|カ月|ミリ秒|営業日|時間|年|日|分(?![探木割])|秒|週|回|個|件|行|列|人|円|倍|段階|つ|種類|階層|文字|桁|ビット|バイト|[GTMK]B|万|億|台|点|問)")
    static let numSkip: Set<String> = ["1つ", "1回", "1台", "1人", "1件", "1個", "1行", "1列", "1文字", "1点", "1問", "1日", "1年"]

    static let marker = Theme.dyn(0xFFE58A, 0x5A4A14)
    static let markerHot = Theme.dyn(0xFFC14D, 0x94501A)
    static let hideFill = Theme.dyn(0x2C3A57, 0x9DB8E6)
}

// MARK: - 切り替えバー

struct LessonAidBar: View {
    @Binding var mode: LessonAidMode
    let total: Int
    let opened: Int
    var revealAll: () -> Void = {}
    var hideAgain: () -> Void = {}
    /// カード（サクッと・ふつう）では切り替えだけを小さく出す
    var compact = false

    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            HStack(spacing: 4) {
                ForEach(LessonAidMode.allCases) { m in
                    let on = m == mode
                    Button {
                        withAnimation(.easeOut(duration: 0.2)) { mode = m }
                    } label: {
                        Text(m.title)
                            .font(.system(size: 14, weight: .bold))
                            .lineLimit(1).minimumScaleFactor(0.8)
                            .foregroundStyle(on ? Color.white : Theme.navy)
                            .frame(maxWidth: .infinity, minHeight: compact ? 32 : 38)
                            .background(RoundedRectangle(cornerRadius: 10, style: .continuous).fill(on ? Theme.navyFill : Color.clear))
                            .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityAddTraits(on ? .isSelected : [])
                    .accessibilityIdentifier("lessonAid-\(m.rawValue)")
                }
            }
            .padding(3)
            .background(RoundedRectangle(cornerRadius: 12, style: .continuous).fill(Theme.card))
            .overlay(RoundedRectangle(cornerRadius: 12, style: .continuous).stroke(Theme.line, lineWidth: 1))

            switch compact ? .plain : mode {
            case .mark:
                VStack(alignment: .leading, spacing: 4) {
                    HStack(spacing: 12) {
                        legend(Text("言葉").bold().foregroundColor(Theme.ink), bg: LessonAid.marker, label: "試験に出る")
                        legend(Text("言葉").bold().foregroundColor(Theme.ink), bg: LessonAid.markerHot, label: "よく出る")
                        legend(Text("30日").bold().foregroundColor(Theme.navy).underline(color: Theme.blue.opacity(0.45)), bg: .clear, label: "数字")
                    }
                    HStack(spacing: 12) {
                        legend(Text("言葉").foregroundColor(Theme.blue).underline(), bg: .clear, label: "用語（押すと説明）")
                        legend(Text("文").foregroundColor(Theme.ink).underline(pattern: .dot, color: Theme.orange), bg: .clear, label: "まちがえやすい")
                    }
                }
                .font(.system(size: 11.5))
            case .hide:
                HStack {
                    Text("かくした言葉 \(total)個・めくった \(opened)個").captionStyle()
                    Spacer(minLength: 4)
                    Button("全部めくる", action: revealAll).font(.system(size: 13, weight: .bold))
                    Button("もう一度かくす", action: hideAgain).font(.system(size: 13, weight: .bold))
                }
                .tint(Theme.blue)
            case .plain:
                EmptyView()
            }
        }
    }

    private func legend(_ sample: Text, bg: Color, label: String) -> some View {
        HStack(spacing: 4) {
            sample.padding(.horizontal, 2).background(bg, in: RoundedRectangle(cornerRadius: 3))
            Text(label).foregroundStyle(Theme.inkSoft)
        }
    }
}

// MARK: - 本文1行の表示

private enum AidTip: Identifiable {
    case key(String), term(Int)
    var id: String {
        switch self { case .key(let k): return "k|" + k; case .term(let i): return "t|\(i)" }
    }
}

struct LessonAidLine: View {
    let line: LessonAid.Line
    /// かくす言葉の範囲（長文は節番号、カードはカードの位置）
    let scope: String
    /// ブロック番号.行番号（数字の id に使う）
    let lineId: String
    let mode: LessonAidMode
    let keys: [String: Int]
    let hot: Set<String>
    let pointDesc: [String: String]
    var size: CGFloat = 15
    var lineSpacing: CGFloat = 5
    @Binding var revealed: Set<String>
    @State private var tip: AidTip?

    private let glossary = ContentRepository.shared.glossary

    var body: some View {
        HStack(alignment: .firstTextBaseline, spacing: 8) {
            if line.bullet {
                Circle().fill(Theme.navy.opacity(0.55)).frame(width: 6, height: 6).alignmentGuide(.firstTextBaseline) { $0[.bottom] + 4 }
            }
            Text(attributed)
                .font(.system(size: size))
                .foregroundStyle(Theme.ink)
                .lineSpacing(lineSpacing)
                .tint(Theme.blue)
                .fixedSize(horizontal: false, vertical: true)
                .environment(\.openURL, OpenURLAction { url in handle(url) })
                .popover(item: $tip) { t in
                    tipView(t).presentationCompactAdaptation(.popover)
                }
        }
        .padding(.leading, line.bullet ? 4 : 0)
    }

    private func handle(_ url: URL) -> OpenURLAction.Result {
        guard url.scheme == "aid", let host = url.host else { return .systemAction }
        let rest = url.path.removingPercentEncoding.map { String($0.dropFirst()) } ?? ""
        if host == "n" {
            let id = "\(scope)|#\(lineId).\(rest)"
            if mode == .hide && !revealed.contains(id) { withAnimation(.easeOut(duration: 0.2)) { _ = revealed.insert(id) } }
        } else if host == "k" {
            let id = "\(scope)|\(rest)"
            if mode == .hide && !revealed.contains(id) {
                withAnimation(.easeOut(duration: 0.2)) { _ = revealed.insert(id) }
            } else {
                tip = .key(rest)
            }
        } else if host == "t", let i = Int(rest), i >= 0, i < glossary.count {
            tip = .term(i)
        }
        return .handled
    }

    private var attributed: AttributedString {
        var out = AttributedString("")
        for (si, s) in line.sentences.enumerated() {
            for (gi, seg) in s.segs.enumerated() {
                var a = AttributedString(seg.text)
                switch seg.kind {
                case .plain:
                    break
                case .key(let k):
                    let hidden = mode == .hide && !revealed.contains("\(scope)|\(k)")
                    a.link = URL(string: "aid://k/" + (k.addingPercentEncoding(withAllowedCharacters: .urlPathAllowed) ?? ""))
                    a.inlinePresentationIntent = .stronglyEmphasized
                    if hidden {
                        a.foregroundColor = LessonAid.hideFill
                        a.backgroundColor = LessonAid.hideFill
                    } else {
                        a.foregroundColor = Theme.ink
                        a.backgroundColor = hot.contains(k) ? LessonAid.markerHot : LessonAid.marker
                    }
                case .num:
                    a.inlinePresentationIntent = .stronglyEmphasized
                    if mode == .hide {
                        a.link = URL(string: "aid://n/\(si).\(gi)")
                        if !revealed.contains("\(scope)|#\(lineId).\(si).\(gi)") {
                            a.foregroundColor = LessonAid.hideFill
                            a.backgroundColor = LessonAid.hideFill
                        } else {
                            a.foregroundColor = Theme.navy
                        }
                    } else {
                        a.foregroundColor = Theme.navy
                        a.underlineStyle = Text.LineStyle(pattern: .solid, color: Theme.blue.opacity(0.45))
                    }
                case .term(let gi):
                    a.link = URL(string: "aid://t/\(gi)")
                    a.foregroundColor = Theme.blue
                    a.underlineStyle = .single
                }
                if s.caution && mode == .mark, case .plain = seg.kind {
                    a.underlineStyle = Text.LineStyle(pattern: .dot, color: Theme.orange)
                }
                out.append(a)
            }
        }
        return out
    }

    @ViewBuilder
    private func tipView(_ t: AidTip) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            switch t {
            case .key(let k):
                let n = keys[k] ?? 0
                Text("試験に出る言葉").font(.system(size: 11, weight: .bold)).foregroundStyle(Theme.ink)
                    .padding(.horizontal, 8).padding(.vertical, 2)
                    .background(LessonAid.marker, in: Capsule())
                Text(k).font(.system(size: 15, weight: .bold)).foregroundStyle(Theme.navy)
                if let d = pointDesc[k] ?? glossary.first(where: { $0.term == k })?.explanation {
                    Text(d).font(.system(size: 13)).foregroundStyle(Theme.ink).fixedSize(horizontal: false, vertical: true)
                }
                Text("このレッスンの問題で \(n)問の答えになる言葉です\(hot.contains(k) ? "（よく出ます）" : "")。")
                    .font(.system(size: 12)).foregroundStyle(Theme.inkSoft).fixedSize(horizontal: false, vertical: true)
            case .term(let i):
                let e = glossary[i]
                Text("用語").font(.system(size: 11, weight: .bold)).foregroundStyle(Theme.navy)
                    .padding(.horizontal, 8).padding(.vertical, 2)
                    .background(Theme.blue.opacity(0.12), in: Capsule())
                Text(e.term).font(.system(size: 15, weight: .bold)).foregroundStyle(Theme.navy)
                Text(e.explanation).font(.system(size: 13)).foregroundStyle(Theme.ink).fixedSize(horizontal: false, vertical: true)
            }
        }
        .padding(14)
        .frame(width: 280, alignment: .leading)
    }
}

// MARK: - 印つきの本文（長文の節・カード1枚で共用）

struct LessonAidBlocks: View {
    let blocks: [LessonAid.Block]
    let scope: String
    let mode: LessonAidMode
    let lex: LessonAid.Lexicon
    var size: CGFloat = 15
    var lineSpacing: CGFloat = 5
    @Binding var revealed: Set<String>

    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            ForEach(Array(blocks.enumerated()), id: \.offset) { bi, block in
                switch block {
                case .code(let code):
                    CodeBlock(code: code, size: 12)
                case .lines(let lines):
                    ForEach(Array(lines.enumerated()), id: \.offset) { li, line in
                        LessonAidLine(line: line, scope: scope, lineId: "\(bi).\(li)", mode: mode,
                                      keys: lex.keys, hot: lex.hot, pointDesc: lex.pointDesc,
                                      size: size, lineSpacing: lineSpacing, revealed: $revealed)
                    }
                }
            }
        }
    }
}
