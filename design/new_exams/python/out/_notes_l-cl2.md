# l-cl2 メモ（継承・イテレータ・ジェネレータ）
- check.py: OK。正解位置 {0:10, 1:10, 2:10, 3:10}。本文 9,094字・6節（SPEC の目安 9,000字をわずかに超えるが check.py の上限 9,500 以内）。コードを含む問題 24問、run 付き 21問。否定問題は d-02 の1問。
- run の付かないコードは Python 3.9 で動かして確かめた：d-01 のア〜ウは3つとも TypeError、エだけ name と hours が入る。d-06 はアが TypeError・イが [2, 4]・ウが [0, 2, 4]・エが [[2, 4]]。b-15 はア list・イ generator・ウ set・エ SyntaxError（syntaxErrorOK: true）。カードの例（sum([True, False, True]) は 2、57 // 10 * 10 は 50、iter([1, 2]) の続き、_Shop__code）も確かめた。
- 4つのコード候補から選ぶ型：b-15・d-01・d-06。前のレッスンと組み合わせた問題：q-03（//）・q-04（for）・q-09（try/except）・q-11（%）・q-13（range）・q-14（辞書 items）・d-06（range・リスト内包表記）・d-09（try・range）・d-10（クラス変数・ジェネレータ式・sum）。
- 多重継承は「深さ優先・左から右」の考え方だけを扱い、ひし形（同じ先祖で合流する形）の MRO は問題にしていない。本文では「実際は Python が調整した MRO」と1文だけ添えた。
- b-02 の誤答「class SalesReport: Report」は構文エラーではなく、本体が Report という式の、基底クラスのないクラスになる（3.9 で確認）。×の理由もそのとおりに書いた。
- d-10 は sum(isinstance(...) for ...) で True を 1 として足す。bool が int の派生であることは本文2節とカードに書いた。
- エラーメッセージの文面は問わず、例外の型名（AttributeError・TypeError・StopIteration・NameError）だけで問うている。
