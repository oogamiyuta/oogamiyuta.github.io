#!/usr/bin/env python3
"""Offline self-test for this GitHub Pages site (stdlib only).

Checks: required files, HTML basics (lang/title/meta/viewport/canonical/OGP),
semantic tags, img alt, local link targets, sitemap/robots, and that the
repo-list script only uses the public GitHub API without innerHTML.
Exit code 0 = all checks passed.
"""
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(cond, message):
    if cond:
        print(f"OK   {message}")
    else:
        print(f"FAIL {message}")
        errors.append(message)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.metas = {}
        self.links = []
        self.imgs = []
        self.title = ""
        self._in_title = False
        self.html_attrs = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag == "html":
            self.html_attrs = a
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.metas[key] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def parse(name):
    page = Page()
    page.feed((ROOT / name).read_text(encoding="utf-8"))
    return page


def local_refs(name):
    text = (ROOT / name).read_text(encoding="utf-8")
    refs = re.findall(r'(?:href|src)="([^"]+)"', text)
    return [r for r in refs if not r.startswith(("http://", "https://", "#", "mailto:"))]


for name in ["index.html", "404.html", "sitemap.xml", "robots.txt",
             "assets/style.css", "assets/repos.js", "assets/ogp.png",
             "docs/link-check-workflow.yml"]:
    check((ROOT / name).is_file(), f"exists: {name}")

index = parse("index.html")
check(index.html_attrs.get("lang") == "ja", "index: lang=ja")
check(bool(index.title.strip()), "index: title present")
check("width=device-width" in index.metas.get("viewport", ""), "index: viewport")
check(bool(index.metas.get("description")), "index: meta description")
for key in ["og:title", "og:description", "og:type", "og:url", "og:image"]:
    check(bool(index.metas.get(key)), f"index: {key}")
check(index.metas.get("og:image", "").endswith("/assets/ogp.png"), "index: og:image points to assets/ogp.png")
canonical = [l.get("href") for l in index.links if l.get("rel") == "canonical"]
check(canonical == ["https://oogamiyuta.github.io/"], "index: canonical")
for tag in ["header", "nav", "main", "footer"]:
    check(tag in index.tags, f"index: semantic <{tag}>")
check(len(index.imgs) >= 3, "index: portfolio has >=3 images")
check(all((img.get("alt") or "").strip() for img in index.imgs), "index: all img have alt")

notfound = parse("404.html")
check(bool(notfound.title.strip()), "404: title present")
check('href="/"' in (ROOT / "404.html").read_text(encoding="utf-8"), "404: link back to top")

for name in ["index.html", "404.html"]:
    for ref in local_refs(name):
        target = ref.split("#")[0].split("?")[0]
        if not target:
            continue
        path = ROOT / target.lstrip("/")
        if target.endswith("/"):
            path = path / "index.html"
        check(path.is_file(), f"{name}: local ref exists: {ref}")

try:
    ET.parse(ROOT / "sitemap.xml")
    check(True, "sitemap.xml: well-formed XML")
except ET.ParseError as e:
    check(False, f"sitemap.xml: well-formed XML ({e})")
check("https://oogamiyuta.github.io/" in (ROOT / "sitemap.xml").read_text(encoding="utf-8"),
      "sitemap.xml: lists top page")
robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
check("Sitemap: https://oogamiyuta.github.io/sitemap.xml" in robots, "robots.txt: sitemap line")

css = (ROOT / "assets/style.css").read_text(encoding="utf-8")
check("@media (max-width:" in css, "css: responsive breakpoint")
check(":focus-visible" in css, "css: visible focus")

js = (ROOT / "assets/repos.js").read_text(encoding="utf-8")
check("api.github.com/users/oogamiyuta/repos" in js, "repos.js: uses public GitHub API")
check(".innerHTML" not in js, "repos.js: no innerHTML (XSS-safe rendering)")
check("repo.private === false" in js, "repos.js: filters to public repos only")

workflow = (ROOT / "docs/link-check-workflow.yml").read_text(encoding="utf-8")
check("schedule:" in workflow, "workflow template: scheduled link check")
check("secrets." not in workflow, "workflow template: no extra secrets required")

if errors:
    print(f"\n{len(errors)} check(s) failed")
    sys.exit(1)
print("\nAll checks passed")
