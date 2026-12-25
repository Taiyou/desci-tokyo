# DeSci Tokyo サイト（確認用）

desci-tokyo.jp の改修案を HTML にしたものです。いまの公式サイトは https://desci-tokyo.jp/ です。

- 内容を直すとき: `build.py` を編集して `python3 build.py` を実行します（追加のライブラリは不要）。
- 文章は `t("日本語", "English")` の形で並べて書いてあります。日本語ページは `/`、英語ページは `/en/` に出力されます。
- 見た目を直すとき: `assets/style.css` を編集します。
- 確認用のため、検索エンジンに載らない設定（`noindex`）を入れています。正式に公開するときは `build.py` の該当行を消します。
