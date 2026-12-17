# oogamiyuta.github.io

大狼ユタ (oogamiyuta) のWebサイトです。VB.NET開発のポートフォリオと、GitHubの公開リポジトリ一覧 (GitHub APIで自動表示) を掲載しています。

- 公開URL: https://oogamiyuta.github.io/
- 構成: `index.html` / `404.html` / `assets/` (CSS・JavaScript・画像) / `sitemap.xml` / `robots.txt`
- 検証: `python3 scripts/check_site.py` (オフライン自己点検)、`python3 scripts/check_links.py` (リンク検査。`--local-only` で外部接続なし)
- 定期検査: GitHub Actions用ワークフローは `docs/link-check-workflow.yml` に用意しています。現在の自動化認証 (workflowスコープなし) では `.github/workflows/` へ直接追加できないため、未有効化です (追加の秘密情報は不要、毎週リンク切れと自己点検を実行する内容、`permissions: contents: read` のみ)。

### リンク検査ワークフローの手動有効化手順

workflowスコープのある認証で、次を実行してください (GitHubのWeb画面で `.github/workflows/link-check.yml` を新規作成し、`docs/link-check-workflow.yml` の内容を貼り付ける方法でも可)。

1. `gh auth refresh -h github.com -s workflow` でworkflowスコープを追加する
2. PowerShellで `New-Item -ItemType Directory -Force .github\workflows` を実行する
3. `git mv docs/link-check-workflow.yml .github/workflows/link-check.yml` で移動し、先頭2行の有効化手順コメントを削除する
4. `git add -A .github docs`、`git commit -m "Enable link check workflow"`、`git push` の順に実行する
5. GitHubのActionsタブに「Link check」が表示されることを確認し、必要なら「Run workflow」で手動実行して成功を確認する。有効化後はこの手順と上記「未有効化」の記述を更新する

## ライセンス

Copyright (c) 大狼ユタ (oogamiyuta)

- プログラムコード (HTML/CSS/JavaScript等): MITライセンス ([LICENSE](LICENSE) を参照)
- 文章・画像等のコンテンツ: クリエイティブ・コモンズ 表示-非営利 4.0 国際 (CC BY-NC 4.0) ([LICENSE-CONTENT.md](LICENSE-CONTENT.md) を参照)
