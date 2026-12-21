import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-tb4'))
from sections import SECTIONS
from q_basic import BASIC
from q_confirm import CONFIRM
from q_drill import DRILL
from cards import UNITS

DOMAIN = 'techBase'
questions, hints = [], {}
for (qid, pos, q, correct, wrongs, ex, sv, diff, tags, note, hint) in BASIC + CONFIRM + DRILL:
    ch = [w for w, _ in wrongs]
    ch.insert(pos, correct)
    wce, k = {}, 0
    for i in range(4):
        if i == pos: continue
        wce[str(i)] = wrongs[k][1]; k += 1
    questions.append({"id": qid, "question": q, "choices": ch, "correctAnswers": [pos],
                      "explanation": ex, "wrongChoiceExplanations": wce, "domain": DOMAIN,
                      "service": sv, "difficulty": diff, "tags": tags, "beginnerNote": note})
    hints[qid] = hint

out = {
 "lesson": {"id": "l-tb4", "title": "分析とAIの仕組み", "domain": DOMAIN, "estimatedMinutes": 18,
            "summary": "相関係数と回帰分析・最小二乗法でデータの関係を読み、演繹推論と帰納推論の違いを整理します。ニューラルネットワークの学習の仕組みと、CNN・RNN・GANの役割も名前と用途で押さえます。",
            "sections": SECTIONS},
 "questions": questions,
 "cards": {"id": "l-tb4", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "相関係数", "explanation": "二つの項目の直線的な関係の向きと強さを-1から1で表す指標。単位に左右されない。"},
  {"term": "回帰分析", "explanation": "目的変数と説明変数の関係を式で表し、予測や要因の分析に使う手法。"},
  {"term": "最小二乗法", "explanation": "残差（実測値 - 予測値）の二乗和が最小になるよう直線を決める方法。"},
  {"term": "帰納推論", "explanation": "個々の事例から一般的な規則を導く推論。新しい事例で結論が覆ることがある。"},
  {"term": "バックプロパゲーション", "explanation": "出力と正解の誤差を出力層から逆向きにたどり、重みを修正する学習方法。"},
  {"term": "GAN", "explanation": "生成器と識別器を競わせて学習し、本物らしいデータを作るネットワーク。"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-tb4.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(questions), sum(len(s['body']) for s in SECTIONS))
