"""Validate the built site and export external links for Lychee."""
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path("site").resolve()
HOST = "gannazhyrnova.github.io"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.targets.add(a["id"])
        if tag == "a" and a.get("name"):
            self.targets.add(a["name"])
        key = {"a": "href", "img": "src", "script": "src", "link": "href"}.get(tag)
        if key and a.get(key):
            self.links.append((a[key], tag))


pages = {}
for path in ROOT.rglob("*.html"):
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    pages[path] = page

if ROOT / "index.html" not in pages:
    raise SystemExit("Build the site first.")

external = defaultdict(set)
errors = set()
for source, page in pages.items():
    rel = source.relative_to(ROOT).as_posix()
    for raw, tag in page.links:
        url = urljoin(f"https://{HOST}/{rel}", raw)
        parts = urlsplit(url)
        if parts.scheme not in ("https", "http"):
            continue
        # The Nextcloud reference is a separate Pages deployment.
        if parts.hostname != HOST or parts.path.startswith("/tcloc_indproject/"):
            if tag in ("a", "img"):
                external[url].add(rel)
            continue
        target = (ROOT / unquote(parts.path).lstrip("/")).resolve()
        if target.is_dir():
            target /= "index.html"
        if not target.is_relative_to(ROOT) or not target.is_file():
            errors.add(f"{rel}: missing file for {raw}")
        elif parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].targets:
            errors.add(f"{rel}: missing anchor for {raw}")

with Path("external-links.md").open("w", encoding="utf-8") as out:
    for url, sources in sorted(external.items()):
        print(f"- [{', '.join(sorted(sources))}]({url})", file=out)
        print(url, "in", ", ".join(sorted(sources)))

print(f"{len(pages)} HTML files, {len(external)} external URLs, {len(errors)} internal errors")
for error in sorted(errors):
    print(error)
if errors or not external:
    raise SystemExit(1)
