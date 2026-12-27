"""Validate the staged static site without external dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1]).resolve()
base = "https://h3revival.github.io"
pages = {"index.html": ("en", base + "/"), "pt-br/index.html": ("pt-BR", base + "/pt-br/")}
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.lang = None
        self.canonical = []
        self.alternates = {}
        self.h1 = 0
        self.description = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in self.ids, "Duplicate ID: " + a["id"]
            self.ids.add(a["id"])
        if tag == "html": self.lang = a.get("lang")
        if tag == "h1": self.h1 += 1
        if tag == "meta" and a.get("name") == "description": self.description = bool(a.get("content"))
        if tag == "a" and "href" in a: self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical": self.canonical.append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate": self.alternates[a.get("hreflang")] = a.get("href")
        if tag == "img":
            assert "alt" in a, "Missing image alt"
            self.links.append(a["src"])
        if tag == "link" and a.get("rel") in {"icon", "apple-touch-icon"}:
            self.links.append(a["href"])
        if tag == "meta" and (a.get("property") == "og:image" or a.get("name") == "twitter:image"):
            assert a["content"].startswith(base + "/"), "Expected site-hosted preview"
            self.links.append(a["content"][len(base):])
parsed = {}
for name, (lang, url) in pages.items():
    p = Page()
    p.feed((root / name).read_text(encoding="utf-8"))
    p.close()
    assert p.lang == lang and p.canonical == [url], name
    assert p.h1 == 1 and p.description, name
    assert p.alternates == {"en": base + "/", "pt-BR": base + "/pt-br/", "x-default": base + "/"}, name
    parsed[name] = p
for name, p in parsed.items():
    for link in p.links:
        u = urlsplit(link)
        if u.scheme or u.netloc: continue
        path = unquote(u.path)
        target = (root / path.lstrip("/") if path.startswith("/") else (root / name).parent / path) if path else root / name
        if target.is_dir(): target /= "index.html"
        target = target.resolve()
        assert target.is_relative_to(root) and target.is_file() and target.stat().st_size > 0, (name, link)
        if u.fragment:
            key = target.relative_to(root).as_posix()
            assert key in parsed and unquote(u.fragment) in parsed[key].ids, (name, link)
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = [n.text for n in ET.parse(root / "sitemap.xml").findall("s:url/s:loc", ns)]
assert sorted(urls) == sorted(url for _, url in pages.values()), urls
assert "Sitemap: " + base + "/sitemap.xml" in (root / "robots.txt").read_text()
assert (root / "googlece5f1c2d5bbcef32.html").read_text().strip() == "google-site-verification: googlece5f1c2d5bbcef32.html"
print("Static site checks passed.")
