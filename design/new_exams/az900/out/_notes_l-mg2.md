# l-mg2 確認メモ

- 通常、リソースグループのタグはリソース自体へ自動継承されない。一方、Cost Managementのタグ継承設定は費用データに反映するもので、リソース自体へのタグ保存ではない。混同を避けるため両方を記載した。出典：[Microsoft Cost Management の概要](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/overview-cost-management)、[タグを使用した Azure リソースの整理](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources)。
- 予算やアラートだけでは停止しないが、別途アクショングループなどと連携する自動化は可能。本文では両者を区別した。出典：[Microsoft Cost Management の概要](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/overview-cost-management)。
- `python` は WindowsApps の実行エイリアスで利用できなかったため、既存の uv 管理 Python で `-I` オプション付きの同じ検査スクリプトを実行した。
