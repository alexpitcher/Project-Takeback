"""Generate a self-contained public website from reviewed Markdown."""
from pathlib import Path
from html import escape
import re
import shutil
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
BASE = "https://takeback.alexpitcher.co.uk"
REPO = "https://github.com/alexpitcher/Project-Takeback"
PAGES = {
    "home": ("Home", "Pick one job you normally leave to AI, do it yourself from the written instructions, and fix whatever stops you."),
    "example": ("Example", "You built an app with AI. Do you know how it works? A small example, step by step."),
    "peerforum": ("Real project", "Takeback on a real project: could a forum's owner get last night's posts back?"),
    "principles": ("Principles", "Six principles for human-operable AI-assisted engineering."),
    "method": ("Assessment", "A practical evidence-led assessment of human operability."),
    "takeover": ("Takeover", "Recover safely from automation failures and interrupted work."),
    "research": ("Research", "Human factors, developer experience and operational engineering research."),
    "toolkit": ("Toolkit", "Portable instructions and practical templates for your project."),
}
md = MarkdownIt("commonmark", {"html": False}).enable("table")

def decorate(html):
    """Conversation turns, and captioned pictures side by side."""
    html = re.sub(r"<blockquote>\n<p><strong>(Owner|Agent):</strong> (.*?)</p>\n</blockquote>", lambda m: f'<p class="turn {m[1].lower()}"><b>{m[1]}</b> {m[2]}</p>', html, flags=re.S)
    def figures(m):
        images = re.findall(r'<img src="([^"]+)" alt="([^"]*)" title="([^"]*)"', m[0])
        return '<div class="figures">' + "".join(f'<figure><img src="{src}" alt="{alt}" width="1280" height="640"><figcaption>{cap}</figcaption></figure>' for src, alt, cap in images) + "</div>"
    return re.sub(r"<p><img [^\n]*(?:\n<img [^\n]*)*</p>", figures, html)

def anchors(html):
    return re.sub(r"<h2>([^<]+)</h2>", lambda m: f'<h2 id="{re.sub("[^a-z0-9]+", "-", m[1].lower()).strip("-")}">{m[1]}</h2>', html)

def url(key):
    return "/" if key == "home" else f"/{key}/"

def nav(active):
    return "".join(f'<a href="{url(key)}"{" aria-current=page" if key == active else ""}>{label}</a>' for key, (label, _) in PAGES.items() if key not in ("home", "peerforum"))

def layout(key, body, heading):
    title, description = PAGES[key]
    page_title = "Project Takeback" if key == "home" else f"{title} | Project Takeback"
    canonical = BASE + url(key)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(page_title)}</title><meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}"><meta property="og:title" content="{escape(page_title)}"><meta property="og:description" content="{escape(description)}">
<meta name="theme-color" content="#f6f4ec"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css"></head>
<body><a class="skip" href="#main">Skip to content</a>
<header><div class="topbar"><a class="brand" href="/"><span class="mark" aria-hidden="true">T<span>↶</span></span><span>PROJECT<br>TAKEBACK</span></a><nav aria-label="Primary">{nav(key)}</nav><a class="source" href="{REPO}">GitHub ↗</a></div></header>
<main id="main" class="{'home' if key == 'home' else 'inner'}">{body}</main>
<footer><div><a class="footbrand" href="/">Project Takeback</a><p>Open methodology · Maintained by <a href="https://alexpitcher.co.uk">Alex Pitcher</a></p></div><div class="footlinks"><a href="{REPO}">Source</a><a href="/research/">Evidence</a><a href="/toolkit/">Get started</a></div></footer>
</body></html>"""

def generate():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "site" / "assets", DIST / "assets")
    downloads = DIST / "downloads"
    downloads.mkdir()
    shutil.copyfile(ROOT / "skill" / "SKILL.md", downloads / "SKILL.md")
    shutil.copyfile(ROOT / "templates" / "assessment.md", downloads / "assessment.md")
    for key, (label, _) in PAGES.items():
        raw = (ROOT / "docs" / f"{key}.md").read_text(encoding="utf-8")
        heading, content = raw.split("\n", 1)
        assert heading.startswith("# "), key
        heading = escape(heading[2:])
        if key == "home":
            lead, rest = content.strip().split("\n\n", 1)
            intro, article = rest.split("\n\n## ", 1)
            principles = "".join(f'<a href="/principles/#{name.lower()}"><span class="pillar-name">{name}</span><span>{desc}</span></a>' for name, desc in [("Independence", "You can run it yourself."), ("Control", "You can stop it, correct it or redirect it."), ("Recoverability", "You can take over when it fails."), ("Verifiability", "You can check what really happened."), ("Adaptability", "New kinds of work are still possible."), ("Value", "It saves you time.")])
            body = f'''<section class="hero"><div class="hero-copy"><h1>{heading}</h1><p class="lead">{escape(lead)}</p><p class="intro">{escape(intro)}</p><div class="actions"><a class="btn" href="/example/">See how it works</a><a class="secondary" href="/toolkit/">Try it on your project</a></div></div><aside class="hero-panel chat"><h2>Do you know where your app keeps its data?</h2><p class="owner"><b>Owner</b> In the app, I guess?</p><p class="agent"><b>Agent</b> Let’s find out on a test copy. Change the title and update it.</p><p class="owner"><b>Owner</b> I only changed the title. Where did everything go?</p></aside></section><article class="prose home-prose">{decorate(md.render("## " + article))}</article><section class="home-principles"><h2>What it checks for</h2><div class="pillars">{principles}</div></section>'''
        else:
            body = f'<div class="doc-layout"><aside class="sidenav"><p class="eyebrow">Explore Takeback</p>{nav(key)}<a href="{REPO}/blob/main/docs/{key}.md">View source ↗</a></aside><article class="prose"><p class="eyebrow">Project Takeback / {escape(label)}</p><h1>{heading}</h1>{anchors(decorate(md.render(content)))}</article></div>'
        out = DIST / url(key).strip("/")
        out.mkdir(exist_ok=True, parents=True)
        (out / "index.html").write_text(layout(key, body, heading), encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{url(k)}</loc></url>" for k in PAGES) + "</urlset>\n", encoding="utf-8")
    (DIST / "404.html").write_text(layout("home", '<article class="prose"><h1>Page not found</h1><p><a href="/">Return to Project Takeback</a>.</p></article>', "Page not found"), encoding="utf-8")
    print(f"Built {len(PAGES)} pages and downloadable tools in {DIST}")

if __name__ == "__main__":
    generate()
