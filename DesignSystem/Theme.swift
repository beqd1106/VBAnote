import SwiftUI
import UIKit

/// アプリ全体のデザイントークン。
/// 方向性：落ち着いたノート風（クリーム・ネイビー）＋ 学習アプリの親しみ（オレンジ）。
/// 初心者が迷わないよう、シンプル・余白広め・階層明快にする。
enum Theme {

    // MARK: - Color（クリーム地のノート風＋ネイビー/オレンジ）
    // dyn(ライト, ダーク)：端末の表示（または設定「表示」）に合わせて切り替わる。ダーク側はWeb版 app.css の data-theme="dark" と同じ値。
    // navy は文字色として使うのでダークでは明るい青になる。白い文字を乗せる濃紺の面は navyFill を使う。
    static let bg        = dyn(0xF7F3EA, 0x151A22)   // 画面背景（温かみのある生成りクリーム）
    static let card      = dyn(0xFFFFFF, 0x1E2530)   // カード面
    static let navy      = dyn(0x1B2A4A, 0x9DB8E6)   // 主役の濃紺（見出し・重要要素）
    static let blue      = dyn(0x2D7FF0, 0x6AA5FF)   // アクセントの青（リンク・進捗）
    static let blueSoft  = dyn(0xEAF1FE, 0x1F2C42)   // 青の淡い面
    static let orange    = dyn(0xF39220, 0xF5A54A)   // CTA・強調・連続日数の炎
    static let orangeSoft = dyn(0xFBEAD2, 0x3A2D1C)  // オレンジの淡い面
    static let navyFill  = dyn(0x1B2A4A, 0x2D4675)   // 白い文字を乗せる濃紺の面（ボタン・ヒーロー）
    static let deepNavy  = Color(hex: 0x1B2A4A)       // 表示に関係なく濃紺のまま（聞き流しの再生画面の地）
    static let navyAccent = dyn(0x1B2A4A, 0x5B7BC0)  // 分野色の濃紺（白いアイコンの下地にも文字にも使う中間の明るさ）
    static let teal      = dyn(0x18A0A0, 0x3CC0C0)   // 補助アクセント（動向分野）
    static let purple    = dyn(0x7C5CD6, 0x9D84E8)   // 補助アクセント
    static let indigo    = dyn(0x3F51B5, 0x8C9BEA)   // 補助アクセント（分野色）
    static let rose      = dyn(0xD05070, 0xE57D96)   // 補助アクセント（分野色）
    static let amber     = dyn(0xC98A1B, 0xE0A640)   // 補助アクセント（分野色）
    static let slate     = dyn(0x5B6B7B, 0x95A5B6)   // 補助アクセント（分野色）
    static let green     = dyn(0x2BA664, 0x4CC785)   // 正解・成功
    static let red       = dyn(0xE0533D, 0xF07A66)   // 不正解・警告

    static let ink       = dyn(0x29303A, 0xECEFF4)   // 主要テキスト（やや温かい墨）
    static let inkSoft   = dyn(0x8A8170, 0xA2ABB9)   // 補助テキスト（クリームに合う温かいグレー）
    static let line      = dyn(0xEBE3D4, 0x2F3846)   // 区切り線・枠（クリーム系）

    /// exams.json の色名（分野色）から Color を引く
    static func named(_ name: String) -> Color {
        switch name {
        case "navy": return navyAccent
        case "blue": return blue
        case "orange": return orange
        case "teal": return teal
        case "purple": return purple
        case "indigo": return indigo
        case "rose": return rose
        case "amber": return amber
        case "slate": return slate
        case "green": return green
        case "red": return red
        default: return navy
        }
    }

    // MARK: - Spacing（4/8/12/16/24/32/48系）
    enum Space {
        static let xs: CGFloat = 4
        static let s: CGFloat = 8
        static let m: CGFloat = 12
        static let l: CGFloat = 16
        static let xl: CGFloat = 24
        static let xxl: CGFloat = 32
        static let xxxl: CGFloat = 48
    }

    // MARK: - Radius
    enum Radius {
        static let card: CGFloat = 18
        static let chip: CGFloat = 10
        static let button: CGFloat = 14
    }

    // MARK: - Shadow
    static let cardShadowColor = Color(UIColor { $0.userInterfaceStyle == .dark ? UIColor.black.withAlphaComponent(0.35) : UIColor(Color(hex: 0x1B2A4A, alpha: 0.06)) })
    static func cardShadow() -> Color { cardShadowColor }

    /// ライトとダークで値を切り替える色
    static func dyn(_ light: UInt, _ dark: UInt) -> Color {
        let l = UIColor(Color(hex: light)), d = UIColor(Color(hex: dark))
        return Color(UIColor { $0.userInterfaceStyle == .dark ? d : l })
    }
}

// MARK: - 表示（自動・ライト・ダーク）
/// 設定「表示」の選択肢。UserDefaults "appearance" に保存し、アプリの一番外側で preferredColorScheme に渡す。
enum AppAppearance: String, CaseIterable, Identifiable {
    case system, light, dark
    static let key = "appearance"
    var id: String { rawValue }
    var label: String {
        switch self {
        case .system: return "自動"
        case .light: return "ライト"
        case .dark: return "ダーク"
        }
    }
    /// nil＝端末の設定に合わせる
    var colorScheme: ColorScheme? {
        switch self {
        case .system: return nil
        case .light: return .light
        case .dark: return .dark
        }
    }
}

// MARK: - Hex Color init
extension Color {
    init(hex: UInt, alpha: Double = 1.0) {
        self.init(.sRGB,
                  red:   Double((hex >> 16) & 0xFF) / 255.0,
                  green: Double((hex >> 8) & 0xFF) / 255.0,
                  blue:  Double(hex & 0xFF) / 255.0,
                  opacity: alpha)
    }
}

// MARK: - Typography ヘルパ
extension Text {
    func titleStyle() -> some View {
        self.font(.system(size: 24, weight: .bold)).foregroundStyle(Theme.navy)
    }
    func headingStyle() -> some View {
        self.font(.system(size: 18, weight: .bold)).foregroundStyle(Theme.ink)
    }
    func bodyStyle() -> some View {
        self.font(.system(size: 15)).foregroundStyle(Theme.ink)
    }
    func captionStyle() -> some View {
        self.font(.system(size: 13)).foregroundStyle(Theme.inkSoft)
    }
}
