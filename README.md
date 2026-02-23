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
