import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-cs4'))
from sections import SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

def mk(x, kind):
    pos = x['pos']; ch = [None] * 4; wce = {}
    ch[pos] = x['c']
    others = [i for i in range(4) if i != pos]
    for i, (t, r) in zip(others, x['w']):
        ch[i] = t; wce[str(i)] = r
    diff = {'b': 1 if x['id'] in ('b-cs4-01', 'b-cs4-02', 'b-cs4-03', 'b-cs4-13', 'b-cs4-15') else 2, 'q': 2, 'd': 3}[kind]
    return {"id": x['id'], "question": x['q'], "choices": ch, "correctAnswers": [pos],
            "explanation": x['e'], "wrongChoiceExplanations": wce, "domain": "computer",
            "service": x['svc'], "difficulty": diff, "tags": x['tags'],
            "beginnerNote": x.get('note') if kind == 'b' else None}

qs = [mk(x, 'b') for x in QB] + [mk(x, 'q') for x in QQ] + [mk(x, 'd') for x in QD]
hints = {x['id']: x['h'] for x in QB + QQ + QD}
out = {
 "lesson": {"id": "l-cs4", "title": "CPUの高速化と記憶装置", "domain": "computer", "estimatedMinutes": 18,
            "summary": "アキュムレーター・インデックスレジスタ・ベースレジスタとアドレス修飾、スーパーパイプラインとVLIW、SISD〜MIMDの並列処理、アムダールの法則、ディスクキャッシュと書込み方式、ウェアレベリングを学びます。",
            "sections": SECTIONS},
 "questions": qs,
 "cards": {"id": "l-cs4", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "アキュムレーター", "explanation": "演算の結果を一時的に保持し、累算の置き場所になるレジスタ"},
  {"term": "インデックスレジスタ", "explanation": "アドレス部に加える指標を持つレジスタ。配列を順に参照するのに使う"},
  {"term": "ベースレジスタ", "explanation": "領域の基準となる番地を持つレジスタ。プログラムの再配置を支える"},
  {"term": "VLIW", "explanation": "同時に実行する操作をコンパイラが長い命令語にまとめ、並列に実行する方式"},
  {"term": "アムダールの法則", "explanation": "並列化できない部分が性能向上の上限を決めることを示す式"},
  {"term": "ウェアレベリング", "explanation": "フラッシュメモリの書換えを分散させ、回数を平準化して寿命を延ばす技術"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-cs4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(qs), sum(len(s['body']) for s in SECTIONS), len(out['lesson']['summary']))
