# l-al3（科目B 情報セキュリティの事例）追加ドリルの答え合わせ
# このレッスンは事例判断が中心で数値計算はない。宛先欄の表示（qd-al3-07）は実際に模擬して確かめ、
# 性質の分類（01・02）・宛先以外の問題は本文の規則を表にして、drill_out の正解番号と一致するか assert する。
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-al3.json'), encoding='utf-8'))
ans = {q['id']: q['correctAnswers'][0] for q in d['questions']}
ch = {q['id']: q['choices'] for q in d['questions']}

# --- 01・02：本文の定義（見られた=機密性／書き換え・消去=完全性／使えない=可用性）
KIND = {'見られた': '機密性', '書換え': '完全性', '使えない': '可用性'}
events = [('書換え', '機密性'), ('見られた', '完全性'), ('使えない', '可用性'), ('見られた', '可用性')]
ok = [i for i, (ev, prop) in enumerate(events) if KIND[ev] == prop]
assert ok == [ans['qd-al3-01']], ok
# 02：金額の変更＝書換え→完全性。選択肢の定義と性質の対応
defs = ['機密性', '完全性', '可用性', '責任追跡']
assert defs.index(KIND['書換え']) == ans['qd-al3-02']

# --- 07：宛先欄の表示を模擬（To・Cc は全受信者に表示、Bcc は他の受信者に表示しない）
to, cc = ['部長'], ['課長']
bcc = [f'取引先{i}' for i in range(1, 11)]
def visible_to(receiver):
    hdr = set(to) | set(cc)          # ヘッダに載るのは To と Cc だけ
    return hdr - {receiver}
seen = visible_to('取引先1')
others = set(bcc) - {'取引先1'}
pattern = ('部長' in seen, '課長' in seen, bool(seen & others))
opts = [(True, False, False), (True, True, True), (False, False, True), (True, True, False)]
assert opts.index(pattern) == ans['qd-al3-07'], pattern
assert len(others) == 9

# --- 08：脅威ごとの有効な対策（本文）
EFFECT = {'盗聴': {'VPN'}, 'のぞき見': {'防止フィルタ'}}
combos = [('速い回線', 'VPN'), ('VPN', '音量'), ('VPN', '防止フィルタ'), ('明るさ', '無線LAN切断')]
good = [i for i, (a, b) in enumerate(combos) if a in EFFECT['盗聴'] and b in EFFECT['のぞき見']]
assert good == [ans['qd-al3-08']]

# --- 04：最小権限＝担当業務に要る権限だけ（A:入力 B:承認）
need = {'A': {'入力'}, 'B': {'承認'}}
plans = [{'A': {'入力'}, 'B': {'承認'}}, {'A': {'入力', '承認'}, 'B': {'承認'}},
         {'A': {'入力'}, 'B': {'承認', '入力', '修正'}}, {'A': {'閲覧'}, 'B': {'承認', '入力'}}]
mins = [i for i, p in enumerate(plans) if all(p[k] == need[k] for k in need)]
assert mins == [ans['qd-al3-04']]

# --- 09：ログで避けるのは改ざん。参照・複製・アクセス制限・ハッシュ照合は有効（本文）
valid = [True, True, True, False]          # 調査者に参照させないのは不適切
assert valid.index(False) == ans['qd-al3-09']

# --- 残り（本文の該当箇所と照合した正解番号）
expected = {'qd-al3-03': 3,  # 再委託先にも同水準の管理
            'qd-al3-05': 1,  # 共有すると誰が操作したか特定できない
            'qd-al3-06': 0,  # 再起動・初期化は調査に必要な証拠を消す
            'qd-al3-10': 1}  # 公開範囲の定期点検と変更履歴
for k, v in expected.items():
    assert ans[k] == v, k

# 正解位置の分布
from collections import Counter
c = Counter(ans.values())
assert all(2 <= c[i] <= 3 for i in range(4)), c
print('all OK', dict(sorted(c.items())))
