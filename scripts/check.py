"""Check the generated site's local navigation, resources and downloadable source."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent.parent
dist = root / "dist"

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.h1 = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        for name in ("href", "src"):
            if name in attrs:
                self.links.append(attrs[name])

pages = list(dist.rglob("*.html"))
assert len(pages) == 8, pages
for file in pages:
    p = Page()
    p.feed(file.read_text())
    assert p.h1 == 1, (file, p.h1)
    for link in p.links:
        parts = urlsplit(link)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        target = dist / parts.path.lstrip("/") if parts.path.startswith("/") else file.parent / parts.path
        if target.is_dir():
            target /= "index.html"
        assert target.is_file(), (file, link)
for source, dest in [("skill/SKILL.md", "SKILL.md"), ("templates/assessment.md", "assessment.md")]:
    assert (root/source).read_bytes() == (dist/"downloads"/dest).read_bytes()
print(f"Checked {len(pages)} pages, local links, and matching downloadable source")
