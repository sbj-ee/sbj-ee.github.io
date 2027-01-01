#!/usr/bin/env python3
"""Check a production build for missing pages, published drafts, and external resources."""

import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "public"
HOST = "sbj-ee.github.io"
errors = []


def fail(message):
    errors.append(message)


def is_external(url):
    if not url or url.startswith(("#", "data:")):
        return False
    parts = urlsplit(url)
    if parts.scheme or parts.netloc:
        return not (parts.scheme in ("http", "https") and parts.netloc == HOST)
    return False


def check_local(source, url):
    if not url or is_external(url) or url.startswith(("#", "data:", "mailto:")):
        return
    parts = urlsplit(url)
    if not parts.path:
        return
    path = unquote(parts.path)
    target = OUT / path.lstrip("/") if path.startswith("/") else source.parent / path
    if target.is_dir():
        target = target / "index.html"
    if not target.exists():
        fail(f"{source.relative_to(OUT)}: broken local link {url}")


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.source = source
        self.feeds = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        name = self.source.relative_to(OUT)
        if tag in ("script", "iframe", "object", "embed", "form"):
            fail(f"{name}: unexpected <{tag}> element")
        for attr in ("src", "srcset", "poster", "data"):
            if attr in a and a[attr]:
                value = a[attr]
                if is_external(value):
                    fail(f"{name}: external resource {value}")
                elif attr != "srcset":
                    check_local(self.source, value)
        if tag == "link" and a.get("href"):
            href = a["href"]
            if is_external(href):
                fail(f"{name}: external link resource {href}")
            else:
                check_local(self.source, href)
            if a.get("rel") == "alternate":
                self.feeds.add(a.get("type"))
        if tag == "a" and a.get("href"):
            check_local(self.source, a["href"])


for required in ("index.html", "about/index.html", "tags/index.html", "404.html",
                 "atom.xml", "index.xml", "sitemap.xml", "robots.txt",
                 "katex/katex.min.css", "sj-mark.svg", "favicon.ico", "favicon-16x16.png",
                 "favicon-32x32.png", "apple-touch-icon.png"):
    if not (OUT / required).is_file():
        fail(f"Missing required output: {required}")

# The sample post must remain a draft unless its author deliberately publishes it.
draft_markers = []
for source in (ROOT / "content").rglob("*.md"):
    text = source.read_text(encoding="utf-8")
    front = text.split("---", 2)
    if len(front) == 3 and re.search(r"^draft:\s*true\s*$", front[1], re.M | re.I):
        title = re.search(r"^title:\s*[\"']?(.*?)[\"']?\s*$", front[1], re.M)
        if title:
            draft_markers.append(title.group(1))
        if source.name == "index.md":
            output = OUT / source.parent.relative_to(ROOT / "content")
        elif source.name != "_index.md":
            output = OUT / source.relative_to(ROOT / "content").with_suffix("")
        else:
            output = None
        if output is not None and output.exists():
            fail(f"Draft was published: {output.relative_to(OUT)}")

for path in sorted(OUT.rglob("*")):
    if not path.is_file():
        continue
    if path.suffix.lower() in (".js", ".mjs"):
        fail(f"Unexpected JavaScript file: {path.relative_to(OUT)}")
    if path.suffix.lower() not in (".html", ".xml", ".css", ".svg", ".txt"):
        continue
    text = path.read_text(encoding="utf-8")
    for marker in draft_markers:
        if marker in text:
            fail(f"{path.relative_to(OUT)}: contains draft title {marker!r}")
    if path.suffix == ".html":
        page = Page(path)
        page.feed(text)
        for kind in ("application/atom+xml", "application/rss+xml"):
            if kind not in page.feeds:
                fail(f"{path.relative_to(OUT)}: missing {kind} autodiscovery link")
    if path.suffix == ".css":
        for match in re.findall(r"url\(\s*['\"]?([^'\")]+)", text) + re.findall(
            r"@import\s+['\"]([^'\"]+)", text
        ):
            if is_external(match):
                fail(f"{path.relative_to(OUT)}: external CSS resource {match}")
            else:
                check_local(path, match)
    if path.suffix == ".svg":
        for url in re.findall(r'(?:href\s*=\s*["\']|url\(\s*["\']?)([^"\')>]+)', text):
            if is_external(url):
                fail(f"{path.relative_to(OUT)}: external SVG resource {url}")
    if path.suffix == ".xml":
        try:
            tree = ET.parse(path)
        except ET.ParseError as exc:
            fail(f"{path.relative_to(OUT)}: invalid XML: {exc}")
            continue
        for element in tree.iter():
            kind = element.tag
            if kind in (
                "{http://www.w3.org/2005/Atom}content",
                "{http://purl.org/rss/1.0/modules/content/}encoded",
            ):
                content = element.text or ""
                if "<" not in content:
                    fail(f"{path.relative_to(OUT)}: feed content is missing or incorrectly escaped")
                for url in re.findall(r'<(?:img|script|iframe)\b[^>]*\bsrc="([^"]+)"', content):
                    if is_external(url):
                        fail(f"{path.relative_to(OUT)}: external feed resource {url}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"Verified {OUT.name}: required pages, feeds, draft exclusion, local links, and self-hosted resources.")
