# l-dv4 を部品（out/_parts_l-dv4/p*.py）から組み立てて out/l-dv4.json に書く
import json, os, glob
D = os.path.dirname(os.path.abspath(__file__))
g = {}
for p in sorted(glob.glob(os.path.join(D, '_parts_l-dv4', 'p*.py'))):
    exec(open(p, encoding='utf-8').read(), g)
data = {"lesson": g["LESSON"], "questions": g["QS"], "cards": {"id": "l-dv4", "units": g["UNITS"]},
        "hints": g["HINTS"], "glossary": g["GLOSSARY"]}
with open(os.path.join(D, 'l-dv4.json'), 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print('questions', len(data["questions"]), 'body', sum(len(s["body"]) for s in data["lesson"]["sections"]))
