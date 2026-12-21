# Codex の利用枠を、~/.codex/sessions の記録から読む（progress.py と saa/autorun.sh で共用）
#   python -I codex_limits.py wait   … 枠が切れていれば、戻るまでの秒数（+2分）を出す。切れていなければ 0
import glob, json, os, re, sys, time
def read_limits():
    """新しい記録から順に見て、5時間枠・週の枠が入っている最新の値を返す"""
    fs = sorted(glob.glob(os.path.expanduser('~/.codex/sessions/*/*/*/*.jsonl')), key=os.path.getmtime, reverse=True)[:40]
    blocked_until = 0
    for f in fs:
        try: t = open(f, encoding='utf-8', errors='replace').read()
        except OSError: continue
        if 'usage_limit_exceeded' in t[-5000:] and not blocked_until: blocked_until = -1  # 最新の実行が枠切れで終わった
        best = None
        for m in re.finditer(r'"rate_limits":\{', t):
            try: rl, _ = json.JSONDecoder().raw_decode(t, m.end() - 1)
            except Exception: continue
            if (rl.get('primary') or rl.get('secondary')): best = rl
        if best: return best, os.path.getmtime(f), blocked_until
    return None, 0, blocked_until
def wait_seconds():
    rl, _, blocked = read_limits(); now = time.time(); w = 0
    if rl:
        for k in ('primary', 'secondary'):
            x = rl.get(k) or {}
            if x.get('used_percent', 0) >= 97 or (blocked and x.get('used_percent', 0) >= 85):
                w = max(w, int(x.get('resets_at', 0) - now) + 120)
    # 枠切れのとき、codex は記録を残さず「try again at 5:06 AM」とだけ出すことがある。直近の出力から読む
    here = os.path.dirname(os.path.abspath(__file__))
    # 枠切れの表示より後に codex が正常に動いた記録があれば、もう戻っている（リセットの権利を使った場合など）
    ss = glob.glob(os.path.expanduser('~/.codex/sessions/*/*/*/*.jsonl'))
    last_ok = max((os.path.getmtime(f) for f in ss if 'usage_limit' not in open(f, encoding='utf-8', errors='replace').read()[-3000:]), default=0) if ss else 0
    for f in glob.glob(os.path.join(here, '..', 'new_exams', '*', '**', '_*.txt'), recursive=True) + glob.glob(os.path.join(here, '..', 'new_exams', '*', '**', '_*.md'), recursive=True):
        try:
            if now - os.path.getmtime(f) > 3600 or os.path.getmtime(f) < last_ok: continue
            m = re.search(r'usage limit.*?try again at (\d{1,2}):(\d{2}) ?([AP]M)', open(f, encoding='utf-8', errors='replace').read()[-3000:], re.S)
        except OSError: continue
        if not m: continue
        h, mi, ap = int(m.group(1)) % 12, int(m.group(2)), m.group(3)
        if ap == 'PM': h += 12
        lt = time.localtime(os.path.getmtime(f))
        t = time.mktime((lt.tm_year, lt.tm_mon, lt.tm_mday, h, mi, 0, 0, 0, -1))
        if t < os.path.getmtime(f): t += 86400
        w = max(w, int(t - now) + 120)
    return max(0, w)
if __name__ == '__main__':
    if sys.argv[1:] == ['wait']: print(wait_seconds())
    else: print(read_limits())
