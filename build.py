"""src/ の本文に、共通の上部・下部を付けてページを作る（python3 build.py）。

本文は src/<名前>.html（日本語）と src/en/<名前>.html（英語）。書き換えたら流し、続けて
文節の切れ目の印を入れる: uv run --with budoux==0.7.0 python ja_wbr.py .
（印のあるページは飛ばすので、build.py が作り直した直後に流す）
決まりは ~/.agents/shared/personal-apps.md（置くページ・章の並び・問い合わせ・個人情報）。
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
APP = 'Hole Earth'
UPDATED = {'ja': '2026年12月27日', 'en': 'December 27, 2026'}
# 「Hole Earth お問い合わせ」の Google フォーム（日英兼用。2026-12-27 に CITYFALL のフォームを複製して作った）
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLScIg_3A3HuwX0oC3HYY9Hs-oH8bblEGAo0xk6zFM8e-yOhE8w/viewform'

PAGES = {
    'ja': [
        ('privacy', 'プライバシーポリシー', f'iOS アプリ「{APP}」（以下「本アプリ」）が取得する情報と、その取り扱いについて定めます。', '取得する情報とその取り扱いについて'),
        ('terms', '利用規約', f'iOS アプリ「{APP}」をご利用いただくうえでの条件です。', 'ご利用いただくうえでの条件'),
        ('support', 'サポート', f'iOS アプリ「{APP}」へのお問い合わせと、よくある手続きの案内です。', 'お問い合わせ・不具合・購入・記録の削除'),
        ('tokushoho', '特定商取引法に基づく表記', f'iOS アプリ「{APP}」の有料の商品の販売条件です。', '有料の商品の販売条件'),
    ],
    'en': [
        ('privacy', 'Privacy Policy', f'This policy explains what the iOS app “{APP}” (the “App”) collects and how it is handled.', 'What we collect and how we handle it'),
        ('terms', 'Terms of Use', f'The terms for using the iOS app “{APP}”.', 'The terms for using the App'),
        ('support', 'Support', f'How to contact us about the iOS app “{APP}”, and help with common tasks.', 'Contact, bugs, purchases and data deletion'),
    ],
}
WORDS = {
    'ja': dict(docs='文書', home='法的文書とサポート', lead=f'iOS アプリ「{APP}」の文書とサポートです', eyebrow='法的文書', updated='最終更新', read='読む', footer='フッター', other='English', other_href='en/'),
    'en': dict(docs='Documents', home='Legal & Support', lead=f'Documents and support for the iOS app “{APP}”', eyebrow='Legal', updated='Last updated', read='Read', footer='Footer', other='日本語', other_href='../'),
}


def head(lang, title, desc, up):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#1f8fe0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="{up}favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{up}icon-180.png">
<link rel="stylesheet" href="{up}doc.css">
</head>
<body>
<div class="progress" id="progress"></div>
'''


# 上部のメニューの短い名前（幅375の画面で1行に収める。CITYFALL と同じ）
SHORT = {'tokushoho': '特定商取引法'}


def nav(lang, here):
    w, up = WORDS[lang], '' if lang == 'ja' else '../'
    cur = ' aria-current="page"'
    tabs = ''.join(
        f'<a class="nav__tab{" is-active" if n == here else ""}" href="{n}.html"{cur if n == here else ""}>{SHORT.get(n, t)}</a>'
        for n, t, *_ in PAGES[lang])
    # 相手の言語の同じページ。特定商取引法の表記は日本語だけなので、英語は入口へ
    same = here and here != 'tokushoho'
    if lang == 'ja':
        ja_href, en_href = (f'{here}.html' if here else './'), (f'en/{here}.html' if same else 'en/')
    else:
        ja_href, en_href = (f'../{here}.html' if here else '../'), (f'{here}.html' if here else './')
    langs = (f'<a class="nav__lang{" is-active" if lang == "ja" else ""}" href="{ja_href}" hreflang="ja">日本語</a>'
             f'<a class="nav__lang{" is-active" if lang == "en" else ""}" href="{en_href}" hreflang="en">EN</a>')
    return f'''
<header class="site-header">
  <div class="site-header__inner">
    <a class="brand" href="./"><img class="brand__icon" src="{up}icon-64.png" alt="" width="26" height="26">{APP}</a>
    <nav class="nav" aria-label="{w['docs']}">
      <div class="nav__group--docs">{tabs}</div>
      <span class="nav__sep" aria-hidden="true"></span><div class="nav__group--lang">{langs}</div>
    </nav>
  </div>
</header>
'''


def foot(lang):
    w, up = WORDS[lang], '' if lang == 'ja' else '../'
    links = '\n'.join(f'    <a href="{n}.html">{t}</a>' for n, t, *_ in PAGES[lang])
    return f'''<footer class="site-footer">
  <p class="site-footer__brand"><img class="brand__icon brand__icon--sm" src="{up}icon-64.png" alt="" width="18" height="18">{APP}</p>
  <nav class="site-footer__links" aria-label="{w['footer']}">
{links}
  </nav>
  <p class="site-footer__legal">© 2026 {APP}. All rights reserved.</p>
</footer>
'''


SCRIPT = '''<script>
// 読んだところを上の帯で示す（CITYFALL と同じ）
(function () {
  var root = document.documentElement;
  var bar = document.getElementById('progress');
  function draw() {
    var h = root.scrollHeight - window.innerHeight;
    bar.style.transform = 'scaleX(' + (h > 0 ? window.scrollY / h : 0) + ')';
  }
  addEventListener('scroll', draw, { passive: true });
  addEventListener('resize', draw);
  draw();
}());
</script>
</body>
</html>
'''


def page(lang, name, title, sub):
    w = WORDS[lang]
    src = ROOT / 'src' / ('' if lang == 'ja' else 'en') / f'{name}.html'
    body = src.read_text(encoding='utf-8').replace('{{FORM}}', FORM or '#')
    return (head(lang, f'{title} | {APP}', sub, '' if lang == 'ja' else '../') + nav(lang, name) + f'''
<div class="layout">
<main class="doc-main">
<article class="doc-article">
<header class="doc-head">
<p class="doc-eyebrow"><span class="doc-eyebrow__dot" aria-hidden="true"></span>{APP} · {w['eyebrow']}</p>
<h1 class="doc-title">{title}</h1>
<p class="doc-subtitle">{sub}</p>
<div class="doc-meta"><div class="doc-meta__item"><span class="doc-meta__label">{w['updated']}</span><span class="doc-meta__value">{UPDATED[lang]}</span></div></div>
</header>
<div class="doc-body doc-section">
{body}</div>
</article>
{foot(lang)}</main>
</div>
''' + SCRIPT)


def home(lang):
    w, up = WORDS[lang], '' if lang == 'ja' else '../'
    cards = '\n'.join(f'''    <article class="doc-card">
      <h2 class="doc-card__title">{t}</h2>
      <p class="doc-card__desc">{card}</p>
      <div class="doc-card__links"><a class="pill" href="{n}.html">{w['read']}</a></div>
    </article>''' for n, t, _, card in PAGES[lang])
    return (head(lang, f'{w["home"]} | {APP}', w['lead'], up) + nav(lang, None) + f'''
<main class="home">
  <section class="hero">
    <img class="hero__icon" src="{up}icon-512.png" alt="{APP}" width="96" height="96">
    <h1 class="hero__title">{w['home']}</h1>
    <p class="hero__lead">{w['lead']}<br><span class="hero__lead-en"><a href="{w['other_href']}" hreflang="{'en' if lang == 'ja' else 'ja'}">{w['other']}</a></span></p>
  </section>
  <section class="doc-cards" aria-label="{w['docs']}">
{cards}
  </section>
{foot(lang)}</main>
''' + SCRIPT)


if __name__ == '__main__':
    if not FORM:
        print('注意: FORM が空なので、問い合わせのリンクは # のまま')
    for lang, pages in PAGES.items():
        out = ROOT if lang == 'ja' else ROOT / 'en'
        if lang == 'en' and not (ROOT / 'src' / 'en').exists():
            continue
        out.mkdir(exist_ok=True)
        (out / 'index.html').write_text(home(lang), encoding='utf-8')
        for name, title, sub, _ in pages:
            (out / f'{name}.html').write_text(page(lang, name, title, sub), encoding='utf-8')
        print(f'{lang}: {len(pages) + 1} ページ')
