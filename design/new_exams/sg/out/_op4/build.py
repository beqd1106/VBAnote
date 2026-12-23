import sys, json, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sec1, sec2, qb, qq, qd, cards
sys.stdout.reconfigure(encoding='utf-8')
ID = 'l-op4'; AB = 'op4'
S = sec1.S + sec2.S
try:
    import trim
    S = trim.apply(S)
except ImportError:
    pass

def positions(n, seed):
    base = [i % 4 for i in range(n)]
    r = random.Random(seed); r.shuffle(base); return base

questions = []; hints = {}
groups = [('b', qb.B, 1, 11), ('q', qq.Q, 2, 22), ('d', qd.D, 3, 33)]
for pre, items, diff, seed in groups:
    if pre == 'd':
        pos = [0,1,2,3,0,1,2,3,2,3]; random.Random(5).shuffle(pos)
    else:
        pos = positions(len(items), seed)
    for i, it in enumerate(items, 1):
        qid = f'{pre}-{AB}-{i:02d}'
        if pre == 'b':
            q, c, w, e, we, svc, dom, tags, h, bn = it; dif = 1 if i <= 8 else 2
        else:
            q, c, w, e, we, svc, dom, tags, h = it; bn = None; dif = 2 if pre == 'q' and i <= 8 else 3
        p = pos[i - 1]
        ch = list(w); ch.insert(p, c)
        wexp = {}; k = 0
        for j in range(4):
            if j == p: continue
            wexp[str(j)] = we[k]; k += 1
        questions.append({"id": qid, "question": q, "choices": ch, "correctAnswers": [p], "explanation": e,
                          "wrongChoiceExplanations": wexp, "domain": dom, "service": svc, "difficulty": dif,
                          "tags": tags, "beginnerNote": bn})
        hints[qid] = h

d = {"lesson": {"id": ID, "title": "ケース：日々の運用", "domain": "mgmt", "estimatedMinutes": 25,
                "summary": "マルウェア対策・バックアップ・ログ・持出し・パッチ・アクセス権の確認と、点検結果の報告を、部門のリーダーの場面で判断する練習をします。",
                "sections": [{"heading": h, "body": b} for h, b in S]},
     "questions": questions,
     "cards": {"id": ID, "units": cards.U},
     "hints": hints,
     "glossary": [
        {"term": "復元テスト", "explanation": "バックアップから実際にデータを戻し、使えるか・所要時間が許容内かを確かめる作業。"},
        {"term": "3-2-1ルール", "explanation": "元を含め三つのコピー、二種類の媒体、うち一つは別の場所に置く考え方。"},
        {"term": "イミュータブルバックアップ", "explanation": "一定期間、書換えも削除もできない設定で保管する複製。"},
        {"term": "時刻の同期", "explanation": "機器の時計を決められた時刻源に合わせ、ログの前後関係を追えるようにすること。"},
        {"term": "例外承認", "explanation": "ルールどおりにできないとき、代わりの対策と期限を記録して承認を得る手続。"},
        {"term": "アクセス権の棚卸し", "explanation": "IDと権限を人事・契約の情報と照らし、不要なものを外す定期確認。"}]}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l-op4.json')
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
body = ''.join(b for _, b in S)
print('本文', len(body))
for q in questions:
    n = len(q['explanation'])
    if not (80 <= n <= 220): print('解説長', q['id'], n)
for u in cards.U:
    for c in u['cards']:
        if c['t'] == 'point' and len(c['body']) > 150: print('カード長', c['head'], len(c['body']))
