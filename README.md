# md-link-sentinel

Markdown内のリンク切れを検知して、壊れたURLだけを最小レポートするCLI。

## 今日の新規テーマ性
- 既存の daily build 群（focus-chime / standup / flowtest / meeting-closure）とは別領域。
- 「文書品質の自動健全性チェック」に特化した **新規テーマ** として開始。

## MVP (Day 1)
- 入力: 対象ディレクトリ
- 処理: `*.md` を走査して `http/https` リンクを抽出
- 出力: 到達不能リンク一覧（ファイル:行番号つき）

## Quickstart
```bash
python3 scripts/check_links.py .
```

## Watchdog 検証（壊れリンク fixture）
watchdog で検知能力を定期確認するため、意図的な壊れリンク fixture を使った手動検証手順。

```bash
python3 scripts/check_links.py qa-fixtures/broken-links
echo $?  # 期待値: 1
```

期待される結果:
- 標準出力に `broken.example.invalid` を含む到達不能リンクが表示される
- 終了コードが `1`（失敗を正しく検知）

直近の実行ログは `artifacts-broken-fixture-scan.txt` に保存済み。
