"""再採点（2回目）で残った問題の手当て。"""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]/'Resources'
WEB=Path(r'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data')
REPL=[
 ('saa','l-pf1','高IOPSが必要なDBで検討します。','高IOPSと低い遅延が必要なDBで検討します。'),
 ('saa','l-rs6','同一リージョンレプリケーションは同じリージョンのバケットへオブジェクトを複製します。','同一リージョンレプリケーションは、新しいオブジェクトを同じリージョンの別バケットへ自動で継続的に複製します。'),
 ('saa','l-rs6','S3 クロスリージョンレプリケーションは対象オブジェクトを別リージョンのバケットに複製します。','S3 クロスリージョンレプリケーションは、新しい対象オブジェクトを別リージョンのバケットへ自動で継続的に複製します。'),
 ('vba','l-b2','Worksheets("Sheet1")は見出しの名前で指定します。','Worksheets(2)は左から2番目のワークシート、Worksheets("Sheet1")は見出しの名前で指定します。'),
 ('wia','l-ft4','指定したコマンドを実行します。','指定したコマンド（OSの命令）を実行します。'),
 ('wia','l-ft4','クリップボードへ値を設定するか、','クリップボード（OSの一時的な保存領域）へ値を設定するか、'),
]
d={}
def C(e):
    if e not in d: d[e]=json.load(open(R/f'{e}_cards.json',encoding='utf-8'))
    return d[e]
for e,l,a,b in REPL:
    hit=[k for u in C(e)[l]['units'] for k in u['cards'] if k['t']=='point' and a in k['body']]
    assert hit,(e,l,a); hit[0]['body']=hit[0]['body'].replace(a,b,1); assert len(hit[0]['body'])<=160,(a,len(hit[0]['body']))
# 足したEBSスナップショットのカードを、最初にそれを使う問題（b-rs6-04）の前へ
us=C('saa')['l-rs6']['units'];card=None
for u in us:
    for i,k in enumerate(u['cards']):
        if k.get('head')=='EBSスナップショット' and k['body'].startswith('Amazon EBSはEC2で使う'): card=u['cards'].pop(i);break
    if card: break
for u in us:
    ix=[i for i,k in enumerate(u['cards']) if k.get('q')=='b-rs6-04']
    if ix: u['cards'].insert(ix[0],card);break
for e,x in d.items():
    s=json.dumps(x,ensure_ascii=False,separators=(',',':'))
    (R/f'{e}_cards.json').write_text(s,encoding='utf-8');(WEB/f'{e}_cards.json').write_text(s,encoding='utf-8')
print('ok')
