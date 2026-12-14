import json, sys
p = sys.argv[1]
d = json.load(open(p, encoding="utf-8"))
q = [x for x in d["questions"] if x["id"] == "q-tm4-04"][0]
q["choices"] = ["導入先のスポンサーとなる組織", "導入先のユーザーとなる組織", "デジタルプロダクトベンダー", "導入先の顧客となる組織"]
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
