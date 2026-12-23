import os
H = os.path.dirname(os.path.abspath(__file__))
def rep(f, a, b):
    p = os.path.join(H, f)
    s = open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (f, a)
    open(p, 'w', encoding='utf-8').write(s.replace(a, b))
rep("qb.py", "「ハイブリッド」は混成の意味です。何と何の性質が違うのかに注目します。", "分類の軸が「事業者の数」「使う組織の数」「環境の性質」のどれなのかを見分けます。")
rep("qb.py", "「シン」は薄いという意味です。重い仕事をどこが受け持つかを考えます。", "1台の中の分け方や機器の束ね方の話と、端末と向こう側の役割分担の話を区別します。")
rep("qb.py", "メールの本体がどこに置かれるか、端末か、サーバかに注目します。", "まず送る側と受け取る側の約束事を分け、次にメールの本体がどこで整理されるかを比べます。")
