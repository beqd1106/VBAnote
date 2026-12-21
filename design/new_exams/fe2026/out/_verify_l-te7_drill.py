# l-te7 追加ドリルの計算・判定の確かめ
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = {q["id"]: q for q in json.load(open(os.path.join(D, "..", "drill_out", "l-te7.json"), encoding="utf-8"))["questions"]}
def ans(i): q = Q[i]; return q["choices"][q["correctAnswers"][0]]

# qd-te7-01: 主キー重複・非NULL・CHECK BETWEEN 1 AND 5（両端含む）
existing = {"L001"}
rows = [("L001", "M10", 2), ("L002", "M10", 5), ("L003", None, 1), ("L004", "M12", 6)]
ok = [r for r in rows if r[0] not in existing and r[1] is not None and 1 <= r[2] <= 5]
assert len(ok) == 1 and ok[0][0] == "L002" and "L002" in ans("qd-te7-01")

# qd-te7-03: 更新時 CASCADE → 子3行がC10に
child = ["C01"] * 3 + ["C02"] * 2
child = ["C10" if c == "C01" else c for c in child]
assert child.count("C10") == 3 and len(child) == 5 and "C10" in ans("qd-te7-03")

# qd-te7-05: WHERE なし UPDATE → 全行
table = [{"状態": s} for s in ["未出荷", "未出荷", "出荷済", "完了"]]
for r in table: r["状態"] = "出荷済"
assert all(r["状態"] == "出荷済" for r in table) and "すべての行" in ans("qd-te7-05")

# qd-te7-07: ビットマップ NOT(有料 OR 東京)
a, b = "10010110", "01010010"
bit = lambda f: "".join("1" if f(x == "1", y == "1") else "0" for x, y in zip(a, b))
orv = bit(lambda x, y: x or y)
nor = bit(lambda x, y: not (x or y))
andv = bit(lambda x, y: x and y)
notpaid_tokyo = bit(lambda x, y: (not x) and y)
assert orv == "11010110" and nor == "00101001"
assert ans("qd-te7-07") == f"{nor.count('1')}行" == "3行"
assert andv.count("1") == 2 and orv.count("1") == 5 and notpaid_tokyo.count("1") == 1
assert Q["qd-te7-07"]["choices"] == ["1行", "2行", "3行", "5行"]
print("verify OK")
