import os
D = os.path.dirname(os.path.abspath(__file__))
def rep(f, a, b):
    p = os.path.join(D, f)
    s = open(p, encoding='utf-8').read()
    assert a in s, (f, a)
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b, 1))
rep('build.py', "'cards.py']:", "'cards.py', 'polish.py']:")
rep('build.py', "    items = list(wrong); items.insert(p, (ok, None))",
    "    exp += G['EXT'].get(i, '')\n    items = [(G['REP'].get(c, c), w) for c, w in wrong]; items.insert(p, (ok, None))")
rep('cards.py', r"起きた後に見つけます。\n・操作や閲覧ログの定期確認\n・実地の棚卸し\n・帳簿と銀行残高の照合\n予防と組み合わせて使います。", r"起きた後に見つけ、予防と組み合わせます。\n・操作や閲覧ログの定期確認\n・実地の棚卸し\n・帳簿と銀行残高の照合")
rep('cards.py', r"・業務の有効性及び効率性\n・報告の信頼性\n・法令等の遵守\n・資産の保全\n「何のためか」が目的です。", r"目的は「何のためか」です。\n・業務の有効性及び効率性\n・報告の信頼性\n・法令等の遵守と資産の保全")
rep('qb.py', "略称の中に何の責任かを示す文字が入ります。守る対象が情報全般である点にも注目します。", "守る対象が、個人の権利に関わる情報に限るのか、会社の情報全般なのかに注目します。")
rep('qd.py', "略称の真ん中の文字が、何を受け持つかを示します。一人ずつ順に当てはめます。", "投資と活用、守り、変革という受け持ちの違いを、一人ずつ順に当てはめます。")
