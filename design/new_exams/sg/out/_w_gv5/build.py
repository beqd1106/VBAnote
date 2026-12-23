import json, os, random, sys
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
ns = {}
for f in ["sections.py", "qb.py", "qq.py", "qd.py", "cards.py"]:
    exec(compile(open(os.path.join(H, f), encoding="utf-8").read(), f, "exec"), ns)
assert (len(ns["QB"]), len(ns["QQ"]), len(ns["QD"])) == (15, 15, 10)
pos = [i % 4 for i in range(40)]
random.Random(1205).shuffle(pos)
questions, hints, k = [], {}, 0
for prefix, items in (("b", ns["QB"]), ("q", ns["QQ"]), ("d", ns["QD"])):
    for n, it in enumerate(items, 1):
        qtext, right, wrongs, expl, service, diff, tags, hint = it[:8]
        note = it[8] if len(it) > 8 else None
        qid = "%s-gv5-%02d" % (prefix, n)
        p = pos[k]; k += 1
        rest = list(wrongs)
        choices, why = [], {}
        for i in range(4):
            if i == p: choices.append(right)
            else:
                c, r = rest.pop(0); choices.append(c); why[str(i)] = r
        questions.append({"id": qid, "question": qtext, "choices": choices, "correctAnswers": [p],
            "explanation": expl, "wrongChoiceExplanations": why, "domain": "gov", "service": service,
            "difficulty": diff, "tags": tags, "beginnerNote": note})
        hints[qid] = hint
data = {
 "lesson": {"id": "l-gv5", "title": "クラウドとネットワークの基礎", "domain": "gov", "estimatedMinutes": 20,
   "summary": "クラウドの種類と分担、データの保存場所、仮想化、ネットワーク機器と主なプロトコル、VPNや障害の切り分けを、部門でサービスを使う場面に沿って学びます。",
   "sections": ns["SECTIONS"]},
 "questions": questions,
 "cards": {"id": "l-gv5", "units": ns["UNITS"]},
 "hints": hints,
 "glossary": [
  {"term": "SaaS・PaaS・IaaS", "explanation": "完成ソフト、アプリの実行土台、仮想サーバなどの基盤を使うサービスの種類。"},
  {"term": "リージョン", "explanation": "クラウド事業者がデータセンターを置き、利用者が保存先などに選べる地域の単位。"},
  {"term": "ソブリンクラウド", "explanation": "データや運用を特定の国・地域の法令と管理の下に置くことを重視したクラウド。"},
  {"term": "コンテナ型仮想化", "explanation": "OSの中核部分を共有し、アプリの実行環境を分けて動かす軽い仮想化方式。"},
  {"term": "DNS", "explanation": "ドメイン名とIPアドレスを対応付ける仕組み。"},
  {"term": "切り分け", "explanation": "範囲や条件を確かめ、障害の原因がある箇所を順に絞り込むこと。"}]}
out = os.path.join(H, "..", "l-gv5.json")
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("body", sum(len(s["body"]) for s in ns["SECTIONS"]), [len(s["body"]) for s in ns["SECTIONS"]])
for q in questions:
    L = [len(c) for c in q["choices"]]; a = L[q["correctAnswers"][0]]
    if a == max(L) and a >= 1.25 * sorted(L)[-2]: print("long", q["id"], L)
for q in questions:
    h = hints[q["id"]]
    if not 15 <= len(h) <= 90: print("hint", q["id"], len(h))
print("longest-correct", sum(1 for q in questions if len(q["choices"][q["correctAnswers"][0]]) == max(map(len, q["choices"])) and sorted(map(len, q["choices"]))[-1] > sorted(map(len, q["choices"]))[-2]))
