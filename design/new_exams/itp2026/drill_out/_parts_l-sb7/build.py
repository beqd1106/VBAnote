import json, os
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', 'l-sb7.json')
Q = []
for p in ('part1.json', 'part2.json'):
    if os.path.exists(os.path.join(D, p)):
        Q += json.load(open(os.path.join(D, p), encoding='utf-8'))
H = {
 "qd-sb7-01": "図の中に何が順番に並んでいるか、何を軸に描いているかに注目します。",
 "qd-sb7-02": "各要素が何を書く欄かを、本文の九つの要素の説明と照らします。",
 "qd-sb7-03": "キャンバスに書いた内容が、書いた時点でどれだけ確かなものかを考えます。",
 "qd-sb7-04": "試した場所と写真の選び方が、実際に使う現場の条件とどれだけ近いかに注目します。",
 "qd-sb7-05": "各選択肢が試作品を何だと説明しているかを、本文での試作品の位置付けと照らします。",
 "qd-sb7-06": "計画の出発点が、時間軸のどこに置かれているかに注目します。",
 "qd-sb7-07": "この考え方では、何を手掛かりに課題を探し始めるかという順序に注目します。",
 "qd-sb7-08": "外部の企業に自社の機能を使わせるとき、提供する側にどんな危険が生じるかを考えます。",
 "qd-sb7-09": "出資の大きさと、出資を受けた会社の独立性が保たれているかどうかに注目します。",
 "qd-sb7-10": "意見が割れたとき、判断の物差しがそろうのはどんな材料かを考えます。",
}
json.dump({"lessonId": "l-sb7", "questions": Q, "hints": {k: v for k, v in H.items() if any(q['id'] == k for q in Q)}},
          open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(Q))
