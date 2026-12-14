# add_points.py が全資格の「出題ポイント」を作り直すので、アプリと Web で違ってしまった <exam>_lessons.json を Web にそろえる（2026-12-14）
#   python -I design/new_exams/sync_web_lessons.py
import json, os, glob, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
WEB = 'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data'
for p in sorted(glob.glob(os.path.join(ROOT, 'Resources', '*_lessons.json'))):
    w = os.path.join(WEB, os.path.basename(p))
    if not os.path.exists(w): continue
    a = json.load(open(p, encoding='utf-8')); raw = open(w, encoding='utf-8').read()
    if a == json.loads(raw): continue
    open(w, 'w', encoding='utf-8').write(json.dumps(a, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else ''))
    print('そろえた:', os.path.basename(p))
