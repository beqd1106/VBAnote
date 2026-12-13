# Python 3 エンジニア認定基礎試験 レッスン一覧と担当範囲（2026-12-14 案）
出題範囲は OUTLINE.md（公式の章ごとの出題数）。領域ID：basics／control／data／modules／errors／stdlib。
「扱わない」は他レッスンの担当で、それを**問う**問題は作らない（前のレッスンで習った文法をコードの中で使うのはよい。例：関数のレッスンでリストや例外を使う）。
Python 3.9 の範囲で正しいこと（OUTLINE.md 方針2）。

| ID | 領域 | タイトル案 | 扱う | 扱わない（担当） |
|---|---|---|---|---|
| l-bs1 | basics | Pythonの特徴と動かし方 | Pythonが向く用途（自動化・スクリプト・拡張）と特徴（インタープリタ・動的型付け・字下げでブロック・豊富な標準ライブラリ）、インタープリタの起動と終了、対話モード（>>> と ...、最後の式の値 _ ）、`python -c`・スクリプトに引数（sys.argv の基本）、ソースの文字コード（既定はUTF-8・coding 宣言）、コメント #、対話環境の入力行編集・ヒストリ・補完（14章）の考え方 | 演算の詳細（bs2） |
| l-bs2 | basics | 数値と演算 | int と float、/ と // と % と **、演算子の優先順位、負の数の // と %、複素数は存在だけ、変数への代入と未定義の名前（NameError）、対話モードの _、round の基本、浮動小数点の誤差（0.1+0.2）の考え方 | 文字列（bs3） |
| l-bs3 | basics | 文字列 | ' と " とエスケープ、raw文字列 r''、三重引用符と行末の \ 、+ と * による連結と繰り返し、隣り合うリテラルの自動連結、インデックス（負の数）とスライス（省略・範囲外の扱い）、不変（代入で TypeError）、len | 書式化（md2）、文字列メソッドの詳細（stdlib） |
| l-bs4 | basics | リスト入門と最初のプログラム | リストの作成・インデックス・スライス・連結・可変（要素とスライスへの代入）、len、入れ子のリスト、スライスはコピー（浅いコピー）、多重代入（a, b = b, a+b）、while と比較演算子の初歩、print の end 引数 | リストのメソッド（dt1） |
| l-ct1 | control | if・for・range | if/elif/else、for でシーケンスを回す、ループ中にコレクションを変えない（コピーを回す）、range（開始・終了・増分、終了を含まない）、range はリストではない（list(range())）、enumerate の初歩、sum(range()) | break/else（ct2） |
| l-ct2 | control | break・continue・else・pass | break と continue、ループの else 節（break しなかったとき実行）、pass、ループと try の else の違いは1文まで | 関数（ct3） |
| l-ct3 | control | 関数の定義 | def、return と None、docstring の位置、ローカル変数とグローバル変数の参照（関数内での代入はローカル、global 文）、引数は参照の受け渡し（オブジェクトへの参照）、関数もオブジェクト（別名で呼べる） | 引数の種類（ct4） |
| l-ct4 | control | 引数のいろいろ | デフォルト引数（評価は定義時に1回・可変オブジェクトの罠と None を使う回避）、キーワード引数と位置引数の順序の規則、*args（タプル）と **kwargs（辞書）、/ と * による位置専用・キーワード専用引数、引数リストのアンパック（* と **） | lambda（ct5） |
| l-ct5 | control | lambda・アノテーション・コーディングスタイル | lambda 式（式1つ・sort の key）、ドキュメンテーション文字列の書き方の慣習、関数アノテーション（__annotations__、実行時に強制されない）、PEP 8 の主な内容（字下げ4スペース・行の長さ・空行・命名・演算子の前後の空白） | クラス（cl1） |
| l-dt1 | data | リストのメソッド | append・extend・insert・remove・pop・clear・index・count・sort・reverse・copy、sort・reverse・append などリストをその場で変えるメソッドの多くは None を返す（pop は取り出した要素を返す）、sort と sorted の違い、スタック（append/pop）とキュー（collections.deque の popleft） | 内包表記（dt2） |
| l-dt2 | data | リスト内包表記と del | リスト内包表記（for と if の組み合わせ・複数の for の順序）、ネストした内包表記（行列の転置）、zip の初歩、del 文（要素・スライス・変数） | 辞書の内包表記（dt4） |
| l-dt3 | data | タプルと集合 | タプル（カンマで作る・空タプル・要素1つ (x,)・不変だが中の可変オブジェクトは変えられる）、パックとアンパック、集合（重複なし・順序なし・{} は空の辞書・set()）、集合演算（- \| & ^）、集合の内包表記、in による判定 | 辞書（dt4） |
| l-dt4 | data | 辞書とループのテクニック | 辞書（キーはハッシュ可能なもの＝数値・文字列・不変なものだけを含むタプルなど。リストやリストを含むタプルは不可・追加・上書き・del・list(d)・sorted(d)・in）、dict() コンストラクタ、辞書の内包表記、items()・enumerate()・zip()・reversed()・sorted() を使ったループ、条件の連鎖（a < b == c）・and/or の短絡評価と戻り値・シーケンスの比較（辞書順） | 標準ライブラリ（stdlib） |
| l-md1 | modules | モジュールとパッケージ・仮想環境 | import と from import と as、モジュールの検索パス（sys.path）、__name__ == "__main__"、コンパイル済みファイル（__pycache__）、dir()、パッケージと __init__.py、相対インポート、from package import * と __all__、venv で仮想環境を作る意味と手順、pip（install・list・freeze・requirements.txt） | 入出力（md2） |
| l-md2 | modules | 入出力 | f文字列（書式指定 :10・:.3f・!r）、str.format（位置・名前・書式指定）、% 書式（%s・%d・%5.2f の基本。古い方式だが教材にあり出題されうる）、str() と repr()、open とモード（r・w・a・b）、with 文で閉じる、read・readline・for で1行ずつ・write、json の dump/dumps/load/loads | 例外（er1） |
| l-er1 | errors | 構文エラーと例外の処理 | 構文エラー（SyntaxError）と例外の違い、主な例外（ZeroDivisionError・NameError・TypeError・ValueError・IndexError・KeyError）、try/except（複数・タプルでまとめる・順序）、except の as、else 節 | raise（er2） |
| l-er2 | errors | 例外を起こす・後片付け | raise（例外クラスとインスタンス・引数なしで再送出）、例外の連鎖（from）、ユーザー定義例外（Exception を継承）、finally（必ず実行・return との関係）、with 文によるクリーンアップ | クラスの基本（cl1） |
| l-cl1 | errors | クラスの基本とスコープ | 名前空間とスコープ（ローカル→外側→グローバル→組み込み）、nonlocal と global、class 定義、クラスオブジェクトとインスタンス、__init__、self、クラス変数とインスタンス変数（可変のクラス変数の罠）、メソッドオブジェクト | 継承（cl2） |
| l-cl2 | errors | 継承・イテレータ・ジェネレータ | 継承とオーバーライド、super() の初歩、isinstance と issubclass、多重継承は考え方だけ、プライベート変数（_ の慣習と __ による名前修飾）、イテレータ（iter・next・StopIteration・__iter__/__next__）、ジェネレータ（yield）、ジェネレータ式 | 標準ライブラリ（stdlib） |
| l-sl1 | stdlib | 標準ライブラリめぐり1 | os（getcwd・system は存在だけ）、glob、sys（argv・stderr・exit）、argparse の役割、re（findall・sub の基本）、math、random（choice・sample・random・randrange）、statistics（mean・median・variance） | sl2 |
| l-sl2 | stdlib | 標準ライブラリめぐり2 | urllib.request と smtplib は役割だけ、datetime（date・計算・strftime）、データ圧縮（zlib・gzip 等）の役割、timeit と性能計測、doctest と unittest の違い、「電池付属」の考え方（json・sqlite3・csv など） | PartII（sl3） |
| l-sl3 | stdlib | 標準ライブラリめぐりPartII | reprlib・pprint・textwrap・locale、string.Template（$ の置換・safe_substitute）、struct の役割、threading の考え方、logging（レベルと既定の出力）、weakref の考え方、array・collections.deque・bisect・heapq、decimal（10進数の正確な計算・float との違い） | — |
| l-cs1 | 各領域 | 総合：コードを読んで答える | 本番形式の総合問題（コードの出力・エラーになる行・正しい説明）。問題ごとに本来の領域。各領域の配分は OUTLINE.md の比率に近づける | — |
