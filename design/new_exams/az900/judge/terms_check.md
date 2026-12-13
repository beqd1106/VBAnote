s-024 | [Azure Migrate](https://learn.microsoft.com/en-us/azure/migrate/whats-new?view=migrate) | 2026年11月にAzure Catalystへ改称された。 | 「Azure Catalyst（旧Azure Migrate）」と表記する。

t-sub | [サブスクリプション](https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/mca-section-invoice) | 利用料が必ずサブスクリプションごとに請求されるとしている。 | 費用はサブスクリプション別に把握でき、請求書は契約や請求プロファイルによるとする。

t-pair | [リージョンペア](https://learn.microsoft.com/en-us/azure/reliability/cross-region-replication-azure) | ペアは必ず同じ地域内にあるという説明は例外がある。 | 多くは同じ地理的区域内だが、例外もあるとする。

t-key2 | [可用性ゾーン](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-zonal-resource-resiliency) | ゾーンに分けるだけで業務が継続するように読める。 | 継続にはサービスに応じた冗長化や切り替えの設計が必要と補う。

t-ha | [高可用性](https://learn.microsoft.com/en-us/azure/reliability/reliability-virtual-machines) | VMを複数ゾーンに置くだけで業務が継続するように読める。 | 複数ゾーンへの配置に加え、通信振り分けやデータ複製を構成するとする。

t-pe | [プライベートエンドポイント](https://learn.microsoft.com/en-us/azure/private-link/secure-private-link) | 作成するだけでインターネットからの入口が閉じるように読める。 | 公開アクセスの無効化やDNS設定は別途必要と補う。

t-lock | [リソースロック](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources) | 読み取り専用ロックがデータの変更も防ぐように読める。 | ロックは管理操作に適用され、データ操作は制限しないと補う。

t-key3 | [リソースグループ](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources) | グループ削除で中身が必ず削除されるという説明は断定的。 | 原則として中のリソースも削除されるが、削除ロックなどで失敗し得るとする。

t-arm | [Azure Resource Manager](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/control-plane-and-data-plane) | 権限やロックがすべての操作に同じように効くと読める。 | ARMを通る管理操作に適用され、データ操作は別と補う。

t-key1 | 共同責任モデル | SaaSのアプリ運用を常にMicrosoftが担うと読める。 | SaaSのアプリ運用は、そのサービスの提供事業者が担うとする。