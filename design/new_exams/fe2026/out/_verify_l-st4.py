# l-st4 追加ドリルの計算問題の確かめ（qd-st4-06, qd-st4-09）
from datetime import datetime, timedelta

# qd-st4-06: ROI = 利益 / 投資額 * 100、利益 = 回収額 - 投資額
def roi(inv, back): return (back - inv) / inv * 100
a, b = roi(300, 360), roi(500, 575)
assert round(a, 6) == 20 and round(b, 6) == 15 and a > b
assert round(360 / 300 * 100) == 120 and round(575 / 500 * 100) == 115   # 回収額をそのまま分子にした誤り
choices7 = ["A案で、ROIは120％", "A案で、ROIは20％", "B案で、ROIは115％", "B案で、ROIは15％"]
assert choices7.index("A案で、ROIは%d％" % round(a)) == 1

# qd-st4-09: RTO 4時間・RPO 1時間、障害10:00、最終バックアップ8:30、再開13:00
fail, backup, resume = datetime(2026,1,1,10,0), datetime(2026,1,1,8,30), datetime(2026,1,1,13,0)
rto_ok = resume - fail <= timedelta(hours=4)      # 3時間 → 満たす
rpo_ok = fail - backup <= timedelta(hours=1)      # 1時間30分 → 満たさない
assert rto_ok and not rpo_ok
choices9 = ["両方の目標を満たした", "RTOは満たし、RPOは満たさなかった", "RPOは満たし、RTOは満たさなかった", "両方の目標を満たさなかった"]
ans = {(True, True): 0, (True, False): 1, (False, True): 2, (False, False): 3}[(rto_ok, rpo_ok)]
assert ans == 1
print("verify l-st4 OK")
