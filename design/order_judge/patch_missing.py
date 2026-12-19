"""どのカードにも根拠が無かった問題（missing.json）への手当て。iOS と Web の cards.json を両方書き換える。"""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]/'Resources'
WEB=Path(r'C:/Users/user/Desktop/beqd1106-web-/shikakunote/app/data')
REPL=[  # (exam, lesson, 置き換え前, 置き換え後) 略語に正式名を添える・言い切りを直す
 ('aws','l-tec-01','ELBは複数のインスタンス','ELB（Elastic Load Balancing）は複数のインスタンス'),
 ('aws','l-sec-03','ほぼすべてのサービスのすべての操作','すべてのサービスのすべての操作'),
 ('itp','l-ss1','EAは業務・データ','EA（エンタープライズアーキテクチャ）は業務・データ'),
 ('itp','l-sv1','SLMは、SLAの水準','SLM（サービスレベル管理）は、SLAの水準'),
 ('saa','l-pf4','OACはCloudFrontから','OAC（オリジンアクセスコントロール）はCloudFrontから'),
 ('az900','l-ar8','SSOは連携した複数のアプリで','SSO（シングルサインオン）は連携した複数のアプリで'),
 ('az900','l-ar8','MFAは異なる種類の認証要素','MFA（多要素認証）は異なる種類の認証要素'),
 ('g','l-ml1','SVMはクラスを分ける','SVM（サポートベクターマシン）はクラスを分ける'),
 ('vba','l-v2','Sub内の通常のDim変数は、','Sub内でDimした通常の変数（プロシージャレベル変数）は、'),
 ('wia','l-ft1','Chrome、Firefox、Edgeの各モードは、それぞれ同名のブラウザ専用です。','Chrome（Google）、Firefox（Mozilla）、Edge（Microsoft）の各モードは、それぞれ同名のブラウザ専用です。'),
 ('wia','l-ft3','繰り返しやサブルーチンはシナリオの骨組みを作るノードです。','繰り返し・分岐・サブルーチンなどは、シナリオの骨組みを作るノードです。'),
]
INS=[  # (exam, lesson, この問題の直前に入れる, 見出し, 本文)
 ('az900','l-ar3','b-ar3-05','パブリックIP','インターネットからVMへ直接接続するには、VMにパブリックIPアドレスを関連付けます。プライベートIPアドレスは仮想ネットワークの中の通信に使います。'),
 ('az900','l-mg1','b-mg1-03','リージョン','リージョンは、Azureのリソースを置く地理的な範囲です。1つ以上のデータセンターで構成され、東日本や西日本などがあります。'),
 ('az900','l-mg1','b-mg1-06','Azure Marketplace','Azure Marketplaceは、Microsoftやパートナー企業の製品・サービスを探して、Azureで使い始められる場所です。'),
 ('az900','l-mg6','b-mg6-04','Resource Health','Azure Resource Healthは、特定の仮想マシンなど、個々のリソースが正常に動いているかを確認する機能です。'),
 ('az900','l-cs1','b-cs1-10','サブスクリプション','サブスクリプションは、Azureの課金とアクセス管理の境界になる単位です。請求はサブスクリプションごとにまとまり、権限もこの単位で割り当てられます。'),
 ('saa','l-sc4','b-sc4-15','レート制限','AWS WAFのレートベースルールは、一定時間の要求数をIPアドレスなどの条件で集計し、上限を超えた要求をブロックします。'),
 ('saa','l-rs6','b-rs6-13','EBSスナップショット','Amazon EBSはEC2で使うブロックストレージです。EBSスナップショットで内容を保存し、後から新しいボリュームとして復元できます。'),
 ('saa','l-pf1','b-pf1-14','テープの置き換え','Tape Gatewayは、既存のバックアップソフトが使う磁気テープのライブラリを、クラウド上の仮想テープライブラリに置き換えます。'),
 ('saa','l-pf2','b-pf2-03','メモリ最適化','メモリ最適化ファミリーは、大量のデータをメモリ（主記憶）に展開して処理するワークロードに向きます。ディスクへの退避を減らせます。'),
 ('saa','l-pf2','b-pf2-05','高速コンピューティング','高速コンピューティングファミリーは、GPUなどのアクセラレーターを備え、画像処理や機械学習などの並列計算に向きます。'),
 ('saa','l-pf2','b-pf2-09','拡張ネットワーキング','拡張ネットワーキングは、EC2のネットワーク性能を高める機能です。帯域やパケット処理性能が上がり、遅延も下がります。'),
 ('saa','l-pf6','b-pf6-14','DataSync','AWS DataSyncは、社内のファイルサーバーなどからネットワーク経由でデータをAWSへ移します。変わった分だけの転送や定期実行も自動化できます。'),
 ('saa','l-co2','b-co2-04','One Zone-IA','S3 One Zone-IAは、作り直せる低頻度データを1つのAZに安く保存するクラスです。必要なときはすぐに読み出せます。'),
 ('saa','l-co2','b-co2-05','Glacier Instant Retrieval','S3 Glacier Instant Retrievalは、めったに読まないアーカイブを複数のAZに保存するクラスです。必要なときはミリ秒単位ですぐ取り出せます。'),
 ('saa','l-cs1','b-cs1-09','SQS標準キュー','SQSの標準キューは極めて高いスループットを持ちます。配信は少なくとも1回で、順序はベストエフォートのため、重複や順不同が起こり得ます。'),
 ('saa','l-cs1','b-cs1-11','SNSのしくみ','Amazon SNSはpub/sub型の通知サービスです。トピックへ送ったメッセージを、複数の購読先へ同時にプッシュ配信します。'),
 ('saa','l-cs1','b-cs1-15','スポットインスタンス','スポットインスタンスは、AWSの余剰のEC2容量を大きな割引で使う購入方法です。AWSが容量を必要とすると中断されるため、中断に対応できる処理に向きます。'),
]
MOVE=[('wia','l-ft1','b-ft1-11','ブラウザ専用モード'),('wia','l-ft1','b-ft1-15','ブラウザ専用モード')]
data={}
def cards(e):
    if e not in data: data[e]=json.load(open(R/f'{e}_cards.json',encoding='utf-8'))
    return data[e]
for e,l,a,b in REPL:
    hit=[k for u in cards(e)[l]['units'] for k in u['cards'] if k['t']=='point' and a in k['body']]
    assert len(hit)>=1,(e,l,a); hit[0]['body']=hit[0]['body'].replace(a,b,1); assert len(hit[0]['body'])<=170,(e,l,len(hit[0]['body']))
for e,l,q,h,b in INS:
    assert len(b)<=150,(q,len(b))
    for u in cards(e)[l]['units']:
        ix=[i for i,k in enumerate(u['cards']) if k.get('q')==q]
        if ix: u['cards'].insert(ix[0],{'t':'point','head':h,'body':b}); break
    else: raise SystemExit(f'not found {q}')
for e,l,q,h in MOVE:
    us=cards(e)[l]['units']
    card=None
    for u in us:
        for i,k in enumerate(u['cards']):
            if k.get('q')==q: card=u['cards'].pop(i); break
        if card: break
    for u in us:
        ix=[i for i,k in enumerate(u['cards']) if k.get('head')==h]
        if ix: u['cards'].insert(ix[0]+1+sum(1 for k in u['cards'][ix[0]+1:ix[0]+3] if k.get('q') in ('b-ft1-11',)),card); break
for e,d in data.items():
    s=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    (R/f'{e}_cards.json').write_text(s,encoding='utf-8'); (WEB/f'{e}_cards.json').write_text(s,encoding='utf-8')
print('ok',len(REPL),len(INS),len(MOVE))
