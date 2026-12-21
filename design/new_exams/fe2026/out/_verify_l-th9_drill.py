# qd-th9-04: p × (q + r) − s を一時的な値に分けたときの2つ目の値を確かめる
import json, os, ast
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, "..", "drill_out", "l-th9.json"), encoding="utf-8"))
Q = {q["id"]: q for q in d["questions"]}
tmps = []
def lower(n):
    if isinstance(n, ast.Name): return n.id
    if isinstance(n, ast.BinOp):
        a, b = lower(n.left), lower(n.right)
        op = {ast.Mult: "*", ast.Add: "+", ast.Sub: "-"}[type(n.op)]
        tmps.append((a, op, b)); return f"t{len(tmps)}"
lower(ast.parse("p * (q + r) - s", mode="eval").body)
assert tmps == [("q", "+", "r"), ("p", "*", "t1"), ("t2", "-", "s")], tmps
# 2つ目＝p と (q+r) の積
q4 = Q["qd-th9-04"]
assert q4["choices"][q4["correctAnswers"][0]] == "p と、q と r の和との積"
# 数値でも確かめる（括弧を無視した p*q+r-s とは値が異なる）
p, qq, r, s = 3, 4, 5, 2
assert p * (qq + r) - s == 25 and p * qq + r - s != 25
# qd-th9-05: 間で x が変わると再利用で結果が変わる例
x = 3; y = x * 2; x = 10; z_true = x * 2 + 1; z_reuse = y + 1
assert z_true != z_reuse and Q["qd-th9-05"]["correctAnswers"] == [0]
print("all ok")
