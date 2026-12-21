import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '_parts_l-sb8'))
from sections import LESSON, SECTIONS
from qb import QB
from qq import QQ
from qd import QD
from cards import UNITS

DOMAIN = "strategyBiz"
questions, hints = [], {}
def add(t, kind):
    qid, q, ch, ans, ex, wr, svc, tags, hint = t[:9]
    note = t[9] if len(t) > 9 else None
    wi = [i for i in range(4) if i != ans]
    assert len(wr) == 3, qid
    questions.append({
        "id": qid, "question": q, "choices": ch, "correctAnswers": [ans],
        "explanation": ex,
        "wrongChoiceExplanations": {str(i): w for i, w in zip(wi, wr)},
        "domain": DOMAIN, "service": svc,
        "difficulty": {"b": 1, "q": 2, "d": 3}[kind] if not (kind == "b" and qid.endswith(("14", "15"))) else 2,
        "tags": tags,
        "beginnerNote": note if kind == "b" else None,
    })
    hints[qid] = hint
for t in QB: add(t, "b")
for t in QQ: add(t, "q")
for t in QD: add(t, "d")

glossary = [
    {"term": "デジタルツイン", "explanation": "現実の対象を仮想空間に写し取り、現実から届くデータで更新し続ける再現モデル。"},
    {"term": "サイバーフィジカルシステム（CPS）", "explanation": "現実のデータを集めて分析し、結果を現実の制御や判断に戻す循環の仕組み全体。"},
    {"term": "ベースレジストリ", "explanation": "公的機関が登録・公開し、多くの手続きやサービスが参照する社会の基本データ。"},
    {"term": "エスクローサービス", "explanation": "第三者が代金を一時的に預かり、買い手の受取り確認後に売り手へ支払う仕組み。"},
    {"term": "eKYC", "explanation": "口座開設などで取引を始める際の本人確認を、オンラインで完結させる方法。"},
    {"term": "自動運転レベル", "explanation": "運転の自動化の程度をレベル0〜5で表す段階。運転の主体と異常時の対応で区別する。"},
]
out = {"lesson": dict(LESSON, sections=SECTIONS), "questions": questions,
       "cards": {"id": LESSON["id"], "units": UNITS}, "hints": hints, "glossary": glossary}
p = os.path.join(D, LESSON["id"] + ".json")
with open(p, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("wrote", p, len(questions), "questions", sum(len(s["body"]) for s in SECTIONS), "chars")
