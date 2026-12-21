# l-cs4 追加ドリルの計算確認（qd-cs4-02, 03, 08, 09）
def amdahl(p, n): return 1 / ((1 - p) + p / n)
# qd-cs4-02: アドレス部250の命令が6750番地を参照 → ベースレジスタの値
ea, disp = 6750, 250
base = ea - disp
assert base == 6500 and base + disp == ea
# qd-cs4-03: アドレス部1000、要素8バイト、先頭から5つ先の要素
idx = 8 * 5
assert idx == 40 and 1000 + idx == 1040
# qd-cs4-08: P=0.8, N=4
assert abs(amdahl(0.8, 4) - 2.5) < 1e-9
assert abs(0.8 * 4 - 3.2) < 1e-9          # 誤り：割合×台数
assert abs(1 / (1 - 0.8) - 5) < 1e-9       # 上限
# qd-cs4-09: P=0.9, N=10 は10倍にならない（約5.26倍）
r = amdahl(0.9, 10)
assert abs(r - 1 / 0.19) < 1e-9 and r < 10
print('qd-cs4 all OK', round(r, 2))
