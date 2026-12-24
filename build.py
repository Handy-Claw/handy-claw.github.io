"""Writes the pages from one shared frame. Run: python build.py"""
from pathlib import Path

SITE = "https://handy-claw.github.io/"
REPO = "https://github.com/Handy-Claw/handy-claw.github.io"
CHANNEL = "https://www.youtube.com/@Curious_Deadpan"
UPDATED = "December 24, 2026"
NAV = (("", "Home"), ("privacy.html", "Privacy policy"), ("terms.html", "Terms of service"))

FRAME = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="/"><img src="/logo.svg" alt="" width="32" height="32">Curious Deadpan Publisher</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap">
<p>Curious Deadpan Publisher uses YouTube API Services. It is an independent tool and is not affiliated with, or endorsed by, YouTube or Google.</p>
<p><a href="/privacy.html">Privacy policy</a> · <a href="/terms.html">Terms of service</a> · <a href="{repo}/issues">Contact</a></p>
</div></footer>
</body>
</html>
"""


def write(name, title, description):
    body = (Path(__file__).parent / "content" / (name + ".html")).read_text(encoding="utf-8")
    body = body.replace("{{REPO}}", REPO).replace("{{CHANNEL}}", CHANNEL).replace("{{UPDATED}}", UPDATED)
    page = "" if name == "index" else name + ".html"
    nav = "".join('<li><a href="/%s"%s>%s</a></li>' % (p, ' aria-current="page"' if p == page else "", label)
                  for p, label in NAV)
    html = FRAME.format(title=title, description=description, url=SITE + page, nav=nav, body=body.strip(), repo=REPO)
    (Path(__file__).parent / (name + ".html")).write_text(html, encoding="utf-8", newline="\n")


write("index", "Curious Deadpan Publisher",
      "The in-house tool that uploads Curious Deadpan's finished 3D animated Shorts to its own YouTube channel.")
write("privacy", "Privacy policy | Curious Deadpan Publisher",
      "How Curious Deadpan Publisher accesses, uses, stores, shares and deletes Google user data.")
write("terms", "Terms of service | Curious Deadpan Publisher",
      "The terms for using Curious Deadpan Publisher.")
write("404", "Page not found | Curious Deadpan Publisher", "This page does not exist.")
