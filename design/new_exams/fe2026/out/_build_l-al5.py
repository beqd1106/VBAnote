# l-al5 を _parts_l-al5/ の部品から組み立てて out/l-al5.json に書く
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, '_parts_l-al5')
ns = {}
for f in ['sections.py', 'q_b.py', 'q_q.py', 'q_d.py', 'cards.py', 'hints.py']:
    exec(open(os.path.join(P, f), encoding='utf-8').read(), ns)

def mk(d, basic):
    return {'id': d['id'], 'question': d['q'], 'choices': d['ch'], 'correctAnswers': [d['ans']],
            'explanation': d['ex'], 'wrongChoiceExplanations': {str(k): v for k, v in sorted(d['W'].items())},
            'domain': 'algoB', 'service': d['service'], 'difficulty': d['diff'], 'tags': d['tags'],
            'beginnerNote': d.get('bn') if basic else None}

qs = [mk(d, True) for d in ns['QB']] + [mk(d, False) for d in ns['QQ'] + ns['QD']]
out = {
 'lesson': {'id': 'l-al5', 'title': '科目B 擬似言語の演習', 'domain': 'algoB', 'estimatedMinutes': 20,
            'summary': '科目Bの擬似言語の問題を本番と同じ形で解く演習です。トレース表の作り方、実行回数の数え方、穴埋めと誤り探しの解き方と、探索・整列・スタック・再帰・文字列・ビット演算のよく出る型を学びます。',
            'sections': ns['SECTIONS']},
 'questions': qs,
 'cards': {'id': 'l-al5', 'units': ns['UNITS']},
 'hints': ns['HINTS'],
 'glossary': [
  {'term': 'トレース', 'explanation': 'プログラムを1行ずつ実行したつもりで、変数の値の変化を表に書いて追うこと。'},
  {'term': '逆ポーランド記法', 'explanation': '演算子を後ろに書く式の表し方。スタックを使うと左から順に計算できる。'},
  {'term': '線形探索法（ハッシュ表）', 'explanation': '格納位置が衝突したとき、次の位置へ順に進んで空きを探す方法。'},
  {'term': '最大ヒープ', 'explanation': '親の値が子の値以上になるように、完全二分木を配列で表したもの。'},
  {'term': '累積和', 'explanation': '先頭からその位置までの合計を並べた配列。区間の合計を引き算で求められる。'},
  {'term': 'ビットごとの論理積', 'explanation': '2つの数を2進数で比べ、両方が 1 の桁だけを 1 にする演算。'},
 ],
}
json.dump(out, open(os.path.join(H, 'l-al5.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs), 'questions')
