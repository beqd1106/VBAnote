import Foundation

/// レッスンごとの YouTube 講義動画（流し聞きで覚える）の対応表。
/// 同梱の lecture_videos.json を先に読み、起動後に Web 版と同じ対応表を取りに行って新しい動画を足す。
/// 形式は {"<資格キー>": {"<レッスンID>": {"id": "<YouTube動画ID>", "min": 分}}}（Web の data/videos.json と同じ）。
@MainActor
final class LectureVideos: ObservableObject {
    static let shared = LectureVideos()

    struct Entry: Decodable, Equatable {
        let id: String
        let min: Int?
    }

    @Published private(set) var table: [String: [String: Entry]] = [:]
    private var fetched = false
    private static let remote = URL(string: "https://beqd1106.com/shikakunote/app/data/videos.json")!

    private init() {
        if let url = Bundle.main.url(forResource: "lecture_videos", withExtension: "json"),
           let data = try? Data(contentsOf: url) {
            table = Self.decode(data)
        }
        refreshIfNeeded()
    }

    /// そのレッスンの講義動画。無ければ nil
    func video(exam: String, lesson: String) -> Entry? {
        table[exam]?[lesson]
    }

    /// Web 版の対応表を1回だけ取りに行く。失敗しても同梱の表のまま使う
    func refreshIfNeeded() {
        guard !fetched else { return }
        fetched = true
        Task {
            var req = URLRequest(url: Self.remote, cachePolicy: .reloadIgnoringLocalCacheData, timeoutInterval: 10)
            req.setValue("application/json", forHTTPHeaderField: "Accept")
            guard let (data, resp) = try? await URLSession.shared.data(for: req),
                  (resp as? HTTPURLResponse)?.statusCode == 200 else { return }
            let t = Self.decode(data)
            guard !t.isEmpty else { return }
            // 取ってきた表を優先しつつ、同梱だけにある動画も残す
            var merged = table
            for (exam, m) in t { merged[exam, default: [:]].merge(m) { _, new in new } }
            table = merged
        }
    }

    /// 動画IDは英数字・-・_ の11文字だけを受け付ける（不正な値でURLを作らない）
    private static func decode(_ data: Data) -> [String: [String: Entry]] {
        guard let raw = try? JSONDecoder().decode([String: [String: Entry]].self, from: data) else { return [:] }
        return raw.mapValues { m in
            m.filter { _, e in e.id.count == 11 && e.id.allSatisfy { $0.isASCII && ($0.isLetter || $0.isNumber || $0 == "-" || $0 == "_") } }
        }
    }

    static func watchURL(_ e: Entry) -> URL? {
        URL(string: "https://www.youtube.com/watch?v=\(e.id)")
    }
}
