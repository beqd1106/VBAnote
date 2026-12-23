import os
D = os.path.dirname(os.path.abspath(__file__))


def rep(name, old, new):
    p = os.path.join(D, name)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (name, old[:30], s.count(old))
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))


rep('qb.py', '"通信のたびに作る共通鍵", [', '"通信ごとの共通鍵", [')
rep('qd.py', '"改ざん検知に使っているハッシュ関数を、SHA-256など現行の方式へ切り替える", ["TLSは盗聴を防ぐだけなので、使用をやめる", "ストレージ暗号化は、ログイン中は効かないので、導入をやめる", "SHA-1と併せて、MD5のハッシュ値も追加で付ける"],',
    '"改ざん検知のハッシュ関数を、SHA-256などの方式へ切り替える", ["TLSは署名の代わりにならないので、通信での使用をやめる", "ストレージ暗号化は、ログイン中に効かないので、導入をやめる", "SHA-1の値に加えて、MD5のハッシュ値も併せて付けておく"],')
rep('extra.py', '社内の確認用として使う分には、軽い処理で済む利点は残ります。',
    '第三者への証明が要らない確認には、軽い処理で済む利点があります。')
print('fixed3')
