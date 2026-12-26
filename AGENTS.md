# holeearth-legal

iOS アプリ「Hole Earth」の法務ページ（入口・プライバシーポリシー・利用規約・サポート・特定商取引法に基づく表記）。素の HTML を GitHub Pages で `https://jsakuta.github.io/holeearth-legal/` に公開する。アプリ本体は非公開のリポジトリ `jsakuta/HoleEarth`。

- 作業の前に、個人アプリ共通の決まり `~/.agents/shared/personal-apps.md` を読む（置くページと URL・章の並び・問い合わせ・個人情報）
- 本文は `src/<名前>.html`（日本語）と `src/en/<名前>.html`（英語。特定商取引法の表記は日本語だけ）。直したら `python3 build.py` で組み、続けて `uv run --with budoux==0.7.0 python ja_wbr.py .` で日本語のページに文節の切れ目の印（`<wbr>`）を入れる。組んだページを手で直さない
- 問い合わせは Google フォーム「Hole Earth お問い合わせ」1つ（日英兼用）。URL は `build.py` の `FORM`。リンクは1ページに1か所
- 見た目の `doc.css` は Hole Earth のアプリの画面（空色の地・クリーム色の札・黄色のボタン・丸ゴシック）に合わせた物（2026-12-27。組み方は `cityfall-legal` と同じ）。Web の書体は読み込まない
- BudouX が語の途中で切る所は、`ja_wbr.py` の `GLUE`（つなぐ語）・`SPLIT`（切れ目を足す語）・`NAMES`（空白で折らない名前）に足す。英字の後の空白は、行の頭が助詞にならないよう自動で折らない空白にする。文を足したら、390px の幅で撮って改行を見る
- このリポジトリは公開なので、氏名・メールアドレス・住所を、ページにもコミットにも入れない。コミットの作者は GitHub の匿名のアドレス
- 中身はアプリの作りに合わせる。送る情報（`app/src/services/usage.js`・`server/src/usage.js`）、商品と値段（`app/src/services/shop.js`・`docs/decisions.md`）、画面の名前（`app/src/locales/`）を変えたら、ここも直す
