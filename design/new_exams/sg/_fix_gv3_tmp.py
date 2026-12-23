import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'l-gv3.json')
raw = open(p, encoding='utf-8', newline='').read()
d = json.loads(raw)
# 元の書式を特定して、差分が指摘箇所だけになるようにする
fmt = None
for ind in (None, 1, 2):
    for tail in ('', '\n'):
        for nl in ('\n', '\r\n'):
            if (json.dumps(d, ensure_ascii=False, indent=ind) + tail).replace('\n', nl) == raw:
                fmt = (ind, tail, nl)
print('format', fmt)
Q = {q['id']: q for q in d['questions']}


def setq(i, choices, wrong):
    Q[i]['choices'] = choices
    Q[i]['wrongChoiceExplanations'] = wrong


setq('q-gv3-05', [
    "構成の記録の機器とつながりの情報を、今の状態に改める",
    "変更の記録に入替えの内容を残し、構成の記録は年度末に直す",
    "資産台帳の機器の情報を直し、構成の記録は前のままにする",
    "構成の記録は機器名を直し、つながりは次の障害時に調べる"],
    {"1": "年度末までは、古い情報をもとに変更の影響や障害の範囲を見積もることになります。",
     "2": "資産台帳は財産としての管理に使うもので、どの業務がどの機器に頼るかは古いままです。",
     "3": "障害が起きてから調べるのでは、影響を受ける業務の特定が遅れます。"})
setq('q-gv3-15', [
    "出荷システムの記載を直し、訓練はせずに承認を得て保管する",
    "現状に合わせて計画を直し、訓練で確かめて改善する",
    "今の計画のまま訓練を行い、内容の見直しは次の改定まで待つ",
    "拠点と連絡先の記載を直し、手順の確認は災害の後に行う"],
    {"0": "書き換えた手順で実際に人が動けるのかが、分からないまま残ります。",
     "2": "以前の拠点やシステムを前提にした手順を練習しても、今の非常時には合いません。",
     "3": "手順の漏れや無理が、実際の災害の最中に初めて表に出ます。"})
d['hints']['q-gv3-15'] = "災害の当日に、この計画を手にした担当者が迷わず動けるかを想像します。"
setq('d-gv3-02', [
    "実施前の試験と、元に戻す手順の用意を審査の条件にする",
    "実施前の試験の項目を増やし、戻し方は失敗してから検討する",
    "適用後に動作を確認する担当者を増やし、審査の条件は変えない",
    "適用の日を休日の前夜に移し、事前の準備はこれまでと同じにする"],
    {"1": "試験を増やしても失敗の可能性は残り、起きた後に方法を考えると復旧が長引きます。",
     "2": "不具合に早く気付けても、復旧させる方法が決まっていなければ停止は続きます。",
     "3": "影響の出る時間をずらせても、失敗したときに復旧が遅れる原因は残ります。"})
Q['d-gv3-07']['explanation'] = "供給者管理では、合意と実績を照らして是正を求めます。営業部は停止の日時と影響を具体的に残し、契約を担当する部署を通じて伝えます。部員があきらめていても、こうした事実の記録が是正を求める根拠になります。"

if fmt is None:
    sys.exit('元の書式を再現できないので書き込みを中止')
ind, tail, nl = fmt
open(p, 'w', encoding='utf-8', newline='').write((json.dumps(d, ensure_ascii=False, indent=ind) + tail).replace('\n', nl))
for i in ['q-gv3-05', 'q-gv3-15', 'd-gv3-02', 'd-gv3-07']:
    print(i, [len(c) for c in Q[i]['choices']], Q[i]['correctAnswers'])
