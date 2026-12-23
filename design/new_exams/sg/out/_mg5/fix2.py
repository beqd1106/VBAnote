import json, os
H = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(H, '..', 'l-mg5.json')
d = json.load(open(p, encoding='utf-8'))
svc = {"b-mg5-02": "ISMSの適用範囲", "b-mg5-03": "PDCAと評価", "b-mg5-04": "内部監査とは", "b-mg5-06": "是正処置とは",
       "b-mg5-13": "サイバー概念の識別", "b-mg5-15": "JIS Q 27017", "q-mg5-05": "適用宣言書の内容",
       "q-mg5-07": "予防策の補強", "q-mg5-09": "認証の基準規格", "q-mg5-10": "認証への誤解", "d-mg5-05": "検知策の補強"}
add = {"b-mg5-08": "テーマは、対策の中身で分けた区分です。", "b-mg5-10": "段階で分けるのが、管理策タイプの考え方です。",
       "b-mg5-12": "戻す働きかどうかで見分けます。", "q-mg5-09": "取引先への説明では、認証の範囲もあわせて伝えます。",
       "q-mg5-14": "点検が先、改善が後という順番も確認します。", "q-mg5-15": "最後の記録は、あとから確かめられるようにするためです。"}
for q in d['questions']:
    if q['id'] in svc: q['service'] = svc[q['id']]
    if q['id'] in add: q['explanation'] += add[q['id']]
    assert 80 <= len(q['explanation']) <= 220 and 6 <= len(q['service']) <= 14, q['id']
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
