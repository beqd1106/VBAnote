# Claude の利用枠を、PC に残っている会話記録（~/.claude/projects/**/*.jsonl）だけから推定する。
# - ネットワークにも認証情報にも触れない。読むのはローカルの記録だけ。
# - 「上限に当たった」記録（You've hit your 5-hour limit · resets 1am など）から、その枠で使った量＝上限の目安を出し、
#   いまの枠で使った量をそれと比べて「使った割合（推定）」にする。
#   python -I claude_usage.py   → 推定結果を表示
import glob, json, os, re, statistics, time
from datetime import datetime, timedelta

ROOT = os.path.expanduser('~/.claude/projects')
H5 = 5 * 3600
WEEK = 7 * 86400
# 料金の比（入力=1）。モデルの重さの比。上限の消費はおおむね料金に比例する、という仮定の推定。
W = dict(input_tokens=1.0, cache_read_input_tokens=0.1, output_tokens=5.0)
MODEL = (('opus', 1.0), ('fable', 1.0), ('sonnet', 0.6), ('haiku', 0.2))
HIT = re.compile(r"You've hit your (5-hour|weekly) limit · resets ([0-9:apm]+) \(")
_cache = {}


def ts_of(s):
    try: return datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
    except Exception: return None


def weight(model, u):
    m = next((f for k, f in MODEL if k in (model or '')), None)
    if m is None: return 0.0
    cc = u.get('cache_creation') or {}
    w5, w1 = cc.get('ephemeral_5m_input_tokens'), cc.get('ephemeral_1h_input_tokens')
    write = (w5 or 0) * 1.25 + (w1 or 0) * 2.0 if (w5 is not None or w1 is not None) else (u.get('cache_creation_input_tokens') or 0) * 1.25
    return m * (write + sum((u.get(k) or 0) * f for k, f in W.items()))


def reset_after(t, hm):
    """「1am」「6:10am」「12:30am」を、t より後の最初のその時刻（PC のローカル時刻）にする"""
    m = re.fullmatch(r'(\d{1,2})(?::(\d{2}))?(am|pm)', hm)
    if not m: return None
    h = int(m.group(1)) % 12 + (12 if m.group(3) == 'pm' else 0); mi = int(m.group(2) or 0)
    d = datetime.fromtimestamp(t).replace(hour=h, minute=mi, second=0, microsecond=0)
    if d.timestamp() <= t: d += timedelta(days=1)
    return d.timestamp()


def scan(now):
    """直近15日の記録から、使用（時刻・重み・Sonnetか）と上限に当たった記録を集める。ファイルごとに更新時刻でキャッシュ"""
    use, hits = {}, []
    for p in glob.glob(os.path.join(ROOT, '**', '*.jsonl'), recursive=True):
        try: mt = os.path.getmtime(p)
        except OSError: continue
        if now - mt > 15 * 86400: continue
        c = _cache.get(p)
        if not c or c[0] != mt:
            u_, h_ = {}, []
            try:
                with open(p, encoding='utf-8', errors='replace') as f:
                    for line in f:
                        if '"usage"' not in line and 'hit your' not in line: continue
                        try: d = json.loads(line)
                        except Exception: continue
                        t = ts_of(d.get('timestamp') or '')
                        if t is None: continue
                        msg = d.get('message') or {}
                        if d.get('type') == 'assistant' and msg.get('model') == '<synthetic>':
                            for part in msg.get('content') or []:
                                m = HIT.search(part.get('text') or '') if isinstance(part, dict) else None
                                if m: h_.append([t, m.group(1), m.group(2)])
                            continue
                        u = msg.get('usage')
                        if d.get('type') == 'assistant' and u:
                            k = (msg.get('id') or '') + (d.get('requestId') or '')
                            u_[k] = (t, weight(msg.get('model'), u), 'sonnet' in (msg.get('model') or ''))
            except OSError: continue
            son = bool(u_) and all(v[2] for v in u_.values())   # この記録は Sonnet だけ（裏のエージェント）
            h_ = [(t, k, hm, son) for t, k, hm in h_]
            c = _cache[p] = (mt, u_, h_)
        use.update(c[1]); hits += c[2]
    return sorted(use.values()), sorted(set(hits))


def blocks(ts):
    """5時間枠の区切り（最初の利用の時刻を時で切り捨て→5時間）。[(始まり, 終わり)]"""
    out = []
    for t in ts:
        if not out or t >= out[-1][1]:
            s = t - t % 3600; out.append((s, s + H5))
    return out


def estimate(now=None):
    now = now or time.time()
    use, hits = scan(now)
    if not use: return []
    out = []
    # ---- 5時間枠 ----
    caps = []; known = []
    for t, kind, hm, _ in hits:
        if kind != '5-hour': continue
        r = reset_after(t, hm)
        if not r or any(abs(r - k) < 600 for k in known): continue   # 同じ枠の重複は1回に
        known.append(r)
        cap = sum(w for x, w, _ in use if r - H5 <= x <= t)
        if cap > 0: caps.append(cap)
    cur = None
    fut = [r for r in known if r > now]
    if fut: cur = (min(fut) - H5, min(fut))
    else:
        b = blocks([x for x, _, _ in use])
        if b and b[-1][1] > now: cur = b[-1]
    if caps:
        cap = statistics.median(caps)
        used = sum(w for x, w, _ in use if cur and cur[0] <= x <= now) if cur else 0
        out.append(dict(sys='Claude', win='5時間枠', used=min(100, used / cap * 100), reset=cur[1] if cur else 0,
                        at=now, est=True, note=f'過去に上限に当たった {len(caps)} 回の平均的な量と比べた推定'))
    # ---- 週の枠（上限に当たったのが Sonnet の作業のときは Sonnet の分だけで数える） ----
    wk = [(t, reset_after(t, hm), son) for t, kind, hm, son in hits if kind == 'weekly']
    wk = [x for x in wk if x[1]]
    if wk:
        t0, r0 = min(wk)[:2]
        sonnet_only = any(son for t, r, son in wk if abs(r - r0) < 600)
        nxt = r0
        while nxt <= now: nxt += WEEK
        pick = (lambda s: s) if sonnet_only else (lambda s: True)
        cap = sum(w for x, w, s in use if r0 - WEEK <= x <= t0 and pick(s))
        used = sum(w for x, w, s in use if nxt - WEEK <= x <= now and pick(s))
        if cap > 0:
            out.append(dict(sys='Claude', win='週の枠' + ('（Sonnet）' if sonnet_only else ''), used=min(100, used / cap * 100),
                            reset=nxt, at=now, est=True, note='前回 週の上限に当たったときの量と比べた推定'))
    return out


if __name__ == '__main__':
    for l in estimate():
        print(l['win'], f"{l['used']:.0f}%", datetime.fromtimestamp(l['reset']).strftime('%m/%d %H:%M') if l['reset'] else '-', l['note'])
