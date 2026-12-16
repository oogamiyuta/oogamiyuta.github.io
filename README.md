# oogamiyuta.github.io

大狼ユタ (oogamiyuta) のWebサイトです。VB.NET開発のポートフォリオと、GitHubの公開リポジトリ一覧 (GitHub APIで自動表示) を掲載しています。

- 公開URL: https://oogamiyuta.github.io/
- 構成: `index.html` / `404.html` / `assets/` (CSS・JavaScript・画像) / `sitemap.xml` / `robots.txt`
- 検証: `python3 scripts/check_site.py` (オフライン自己点検)、`python3 scripts/check_links.py` (リンク検査。`--local-only` で外部接続なし)
- 定期検査: GitHub Actions用ワークフローは `docs/link-check-workflow.yml` に用意しています。現在の認証 (workflowスコープなし) では `.github/workflows/` へ直接追加できないため、有効化するにはこのファイルを `.github/workflows/link-check.yml` へ移動してpushしてください (追加の秘密情報は不要、毎週リンク切れと自己点検を実行)。

## ライセンス

Copyright (c) 大狼ユタ (oogamiyuta)

- プログラムコード (HTML/CSS/JavaScript等): MITライセンス ([LICENSE](LICENSE) を参照)
- 文章・画像等のコンテンツ: クリエイティブ・コモンズ 表示-非営利 4.0 国際 (CC BY-NC 4.0) ([LICENSE-CONTENT.md](LICENSE-CONTENT.md) を参照)
