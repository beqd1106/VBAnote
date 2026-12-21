# l-al6 追加ドリルの検算（計算・トレースは qd-al6-02 のファイアウォール照合だけ。他は用語問題）
import json, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, '..', 'drill_out', 'l-al6.json'), encoding='utf-8'))
ans = {q['id']: q['correctAnswers'][0] for q in d['questions']}

# 送信元の集合：管理端末は社内LANの一員
def in_src(src, host):
    return src == 'すべて' or src == host or (src == '社内LAN' and host in ('管理端末', '一般端末'))
def judge(rules, host, svc):
    for s, svc_r, act in rules:
        if s == '上記以外' or (in_src(s, host) and svc_r == svc):
            return act
    return '拒否'
base = [('社内LAN', 'SSH', '拒否'), ('管理端末', 'SSH', '許可'), ('すべて', 'HTTPS', '許可'), ('上記以外', None, '拒否')]
assert judge(base, '管理端末', 'SSH') == '拒否'          # 相談の症状を再現
def ok(rules):  # 管理端末SSHが通り、一般端末SSHは止まり、外部HTTPSは通る
    return judge(rules, '管理端末', 'SSH') == '許可' and judge(rules, '一般端末', 'SSH') == '拒否' and judge(rules, 'インターネット', 'HTTPS') == '許可'
c0 = [base[1], base[0], base[2], base[3]]                 # 規則2を上へ
c1 = base[:3]                                              # 規則4を削除（規則にない通信は通す）
def judge_allow_default(rules, host, svc):
    for s, svc_r, act in rules:
        if in_src(s, host) and svc_r == svc: return act
    return '許可'
c2 = [base[0], base[1], ('社内LAN', 'HTTPS', '許可'), base[3]]  # 規則3の送信元を社内LANに
c3 = [base[0], ('社内LAN', 'SSH', '許可'), base[2], base[3]]    # 規則2の送信元を社内LAN全体に
res = [ok(c0),
       judge_allow_default(c1, '管理端末', 'SSH') == '許可',
       ok(c2), ok(c3)]
assert res == [True, False, False, False], res
assert ans['qd-al6-02'] == 0
print('qd-al6-02 OK')
