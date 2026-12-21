import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-tb6'))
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
 "lesson": {"id": "l-tb6", "title": "生成AIのモデルと活用上の注意", "domain": DOMAIN, "estimatedMinutes": 18,
            "summary": "大規模言語モデル（LLM）の仕組みとRAG、特化型・汎用・マルチモーダルAIの区別を押さえます。プロンプトインジェクションやディープフェイクへの備え、説明可能なAIとヒューマンインザループ、AI利用の原則・指針も整理します。",
            "sections": SECTIONS},
 "questions": questions,
 "cards": {"id": "l-tb6", "units": UNITS},
 "hints": hints,
 "glossary": [
  {"term": "大規模言語モデル（LLM）", "explanation": "大量の文章で事前学習し、続く語を確率で選んで文章を作る、言葉を扱う大規模なモデル。"},
  {"term": "RAG（検索拡張生成）", "explanation": "回答の前に外部の資料を検索してプロンプトに加え、資料にもとづいて答えさせる仕組み。"},
  {"term": "マルチモーダルAI", "explanation": "文章・画像・音声など種類の異なる複数のデータを組み合わせて扱えるAI。"},
  {"term": "プロンプトインジェクション攻撃", "explanation": "生成AIへの入力や読み込む文書に指示を紛れ込ませ、制限を破らせる攻撃。"},
  {"term": "説明可能なAI（XAI）", "explanation": "AIが結果を出した根拠や理由を、人が理解できる形で示す技術や考え方。"},
  {"term": "ヒューマンインザループ（HITL）", "explanation": "AIを使った処理の流れに、人間の確認や最終判断を組み込む考え方。"},
 ],
}
json.dump(out, open(os.path.join(D, 'l-tb6.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(questions), sum(len(s['body']) for s in SECTIONS))
