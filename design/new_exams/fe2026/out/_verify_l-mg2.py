# l-mg2 追加ドリルの計算問題（qd-mg2-02）の答えを確かめる
import json, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-mg2.json'), encoding='utf-8'))
Q = {q['id']: q for q in d['questions']}
def ans(i): q = Q[i]; return q['choices'][q['correctAnswers'][0]]
down = 3 + 36 / 60                      # 3時間36分
svc = 12 * 30                           # 8〜20時×30日
avail = round((1 - down / svc) * 100, 6)
assert avail == 99.0 and ans('qd-mg2-02') == '99.0%'
# 誤答の値
assert round((1 - down / 720) * 100, 6) == 99.5      # 720時間で割る
assert round((1 - down / 240) * 100, 6) == 98.5      # 8時間×30日で割る
assert round(100 - down, 6) == 96.4                  # 停止時間を割合と取り違え
print('verify l-mg2 OK')
