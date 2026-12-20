"""Render projects/<slug>.html for every case study in case_studies.py.

Usage:  python scripts/build_case_studies.py
The Delivery Data Pipeline page is hand-written and is not touched.
"""
import html
from pathlib import Path

from case_studies import STUDIES

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mudathir-salahudeen.github.io/mudathirsalahudeen.github.io/"
CSS_V = 16
JS_V = 15

# Order of the "next case study" links, matching the cards on the home page.
ORDER = ["delivery-data-pipeline"] + [s["slug"] for s in STUDIES]
TITLES = {"delivery-data-pipeline": "Delivery Data Pipeline", **{s["slug"]: s["title"] for s in STUDIES}}

e = html.escape


def page(s):
    code_link = next((u for t, u in s["links"] if "github.com" in u), None)
    if code_link:
        nav_btn = f'\n        <li><a class="btn btn--small" href="{e(code_link)}" target="_blank" rel="noopener">View code</a></li>'
    elif s["links"]:
        nav_btn = f'\n        <li><a class="btn btn--small" href="{e(s["links"][0][1])}" target="_blank" rel="noopener">View live</a></li>'
    else:
        nav_btn = ""
    facts = "\n".join(f"      <li><strong>{e(n)}</strong><span>{e(t)}</span></li>" for n, t in s["facts"])
    orch = f' data-orch="{e(s["orch"])}"' if s["orch"] else ""
    note = f'\n    <p class="case__note">{e(s["note"])}</p>\n' if s["note"] else ""
    body = "\n".join(f"    <h2>{e(h)}</h2>\n{c.strip()}\n" for h, c in s["sections"])
    ctas = "".join(f'\n      <a class="btn" href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in s["links"])
    i = ORDER.index(s["slug"])
    nxt = ORDER[(i + 1) % len(ORDER)]
    url = f"{SITE}projects/{s['slug']}.html"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Case study: {e(s['title'])} | Mudathir Salahudeen</title>
  <meta name="description" content="{e(s['description'])}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="Case study: {e(s['title'])}">
  <meta property="og:description" content="{e(s['og'])}">
  <meta property="og:image" content="{SITE}assets/img/social-card.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="../assets/fonts/poppins-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../assets/css/styles.css?v={CSS_V}">
</head>
<body class="case-page">

<a class="skip" href="#main">Skip to content</a>

<header class="nav">
  <div class="wrap nav__inner">
    <a class="logo" href="../" aria-label="Mudathir Salahudeen, home">MS<span>.</span></a>
    <nav aria-label="Main">
      <ul class="nav__links nav__links--always">
        <li><a href="../#projects">← All projects</a></li>{nav_btn}
      </ul>
    </nav>
  </div>
</header>

<main id="main">
  <article class="case wrap">
    <p class="case__kicker">{e(s['kicker'])}</p>
    <h1>{e(s['title'])}</h1>
    <p class="case__lead">{e(s['lead'])}</p>

    <ul class="case__facts">
{facts}
    </ul>

    <div class="case__figure mini" data-flow="{e(s['flow'])}"{orch}></div>
{note}
{body}
    <div class="case__cta">{ctas}
      <a class="btn btn--ghost" href="../#projects">Back to all projects</a>
    </div>

    <p class="case__next">Next case study: <a href="{nxt}.html">{e(TITLES[nxt])} →</a></p>
  </article>
</main>

<footer class="footer">
  <div class="wrap footer__inner"><span>© <span id="year">2026</span> Mudathir Muhammad Salahudeen</span><span class="footer__links"><a href="https://github.com/Mudathir-Salahudeen" target="_blank" rel="noopener">GitHub</a><a href="https://www.linkedin.com/in/mudathir-salahudeen-49499a1a1/" target="_blank" rel="noopener">LinkedIn</a><a href="mailto:mudasalahu01@gmail.com">Email</a></span></div>
</footer>

<script src="../assets/js/main.js?v={JS_V}" defer></script>
</body>
</html>
"""


def main():
    out = ROOT / "projects"
    for s in STUDIES:
        (out / f"{s['slug']}.html").write_text(page(s), encoding="utf-8")
        print("wrote", f"projects/{s['slug']}.html")
    # sitemap
    urls = [SITE] + [f"{SITE}projects/{slug}.html" for slug in ORDER]
    sm = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n',
        encoding="utf-8")
    print("wrote sitemap.xml with", len(urls), "urls")


if __name__ == "__main__":
    main()
