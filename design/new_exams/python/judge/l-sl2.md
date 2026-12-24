本文だけで解けた: 40/40
（本文だけで解いた40問の答えは、すべて正解と一致。食い違いなし）

確認した実行（Python 3.9.x・scratchpad の l-sl2_*.py）：本文の全コード例（csv・date/timedelta・strftime・datetime差・zlib・gzip・timeit・doctest・unittest）と、本文が文章で書く例外（'8'*'3'=TypeError、int('佐藤')=ValueError、order+14=TypeError、timedelta(months=1)=TypeError、date(2027,2,29)・date(2027,1,35)=ValueError、hours=30で+1日、zlib.compress(str)=TypeError、未圧縮のdecompress=zlib.error、timeitの文字列からprices=NameError、setupにリスト・stmtに数値=ValueError、doctestの//=何も表示されずに通る・/=750.0と333.3333333333333で失敗、unittest=OK／FAILED、test始まりのみ実行）が、すべて本文の記述と一致。run の無い問題（q-sl2-08・q-sl2-12・q-sl2-13・q-sl2-14・d-sl2-03・d-sl2-05〜08・d-sl2-10 と b系のコード）も実際に動かし、正解・誤答の理由とも実際の動きと合った（q-sl2-13 は //だけ通り、/・str()・f文字列は失敗。d-sl2-07 は2例とも失敗。q-sl2-14 は2つ実行）。
C（事実の誤り）・E（解説の矛盾）・F（教材の写し）・本文で解けない・ヒントが答えそのもの、は見つからなかった。

以下は軽い指摘（B：言葉合わせで正解が絞れる）のみ。

b-sl2-10 | B | 誤答2つが「持たない」「しか使えず」と言い切りで、消去で絞れる | 誤答を「テキストだけ圧縮できる」程度の言い切らない文にそろえる
b-sl2-14 | B | 誤答が「決まりはなく」「何も表示されず」で極端、正解だけ具体的 | 誤答を「docstring に書く」など、もっともらしいが誤りの文にする
d-sl2-05 | B | 誤りの文だけ「必ず」「どんなデータでも」の言い切りで目立つ | 他の選択肢も言い切りの強さをそろえるか、「ふつう縮む」型の誤りにする
d-sl2-08 | B | 誤りの文だけ「書かなければならない」の言い切りで目立つ | 他の選択肢にも「〜できる」以外の強い言い方を混ぜ、強さをそろえる
