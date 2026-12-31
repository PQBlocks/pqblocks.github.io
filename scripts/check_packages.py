"""Check the built catalog against its release feed and the Rust guide inventory."""
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urljoin

from gen_docs import RUST_GUIDES, SITE, is_sdk, short


class Catalog(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.hrefs = set()
        self.items = {}
        self.tags = None
        self.canonical = []
        self.h1 = 0
        self.noindex = False
        self.filters = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.depth += 1
        if tag == "a" and self.depth and attrs.get("href"):
            self.hrefs.add(attrs["href"])
        if tag == "h1":
            self.h1 += 1
        if tag == "meta" and attrs.get("name", "").lower() in {"robots", "googlebot"}:
            directives = attrs.get("content", "").lower().replace(",", " ").split()
            self.noindex |= bool({"noindex", "none"}.intersection(directives))
        if tag == "article" and "data-tags" in attrs:
            self.tags = set(attrs["data-tags"].split())
        if tag == "button" and "data-filter" in attrs:
            self.filters.add(attrs["data-filter"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs["href"])
        if tag == "a" and self.tags is not None:
            href = attrs["href"]
            assert href not in self.items, href
            self.items[href] = self.tags

    def handle_endtag(self, tag):
        if tag == "article":
            self.depth -= 1
            self.tags = None


def check(site):
    feed = json.loads((site / "catalog.json").read_text())
    released = feed["packages"]
    lookup = json.loads((site / "packages.json").read_text())
    assert len(lookup) == len(released) + len(feed["rust"])
    texts = [(site / filename).read_text() for filename in ("llms.txt", "llms-full.txt")]
    for item in released + feed["rust"]:
        name = item["import_npm"] if item["ecosystem"] == "npm" else item["package"]
        entry = lookup[name]
        assert entry["version"] == item["version"] and entry["install"] == item["install"], name
        assert all(entry["guide"] in text and entry["install"] in text for text in texts), name
    assert {item["package"] for item in feed["rust"]} == {"pqblocks-" + slug for slug, _, _ in RUST_GUIDES}
    catalog = Catalog()
    catalog.feed((site / "packages/index.html").read_text())
    expected = {short(p) + "/" for p in released}
    rust = {"rust/" + slug + "/" for slug, _, _ in RUST_GUIDES}
    assert set(catalog.items) == expected | rust
    assert len(released) + len(feed["rust"]) == len(catalog.items)
    for item in feed["rust"]:
        page = (site / "packages" / "rust" / item["package"].removeprefix("pqblocks-") / "index.html").read_text()
        assert item["registry"].rsplit("/", 1)[0] in page and item["url"] + "/tree/" + item["tag"] in page
    assert {"SDK", "Python", "npm", "Nim", "Rust", "Quantum-inspired"} <= catalog.filters
    for p in released:
        tags = catalog.items[short(p) + "/"]
        assert ("SDK" in tags) == is_sdk(p), p["package"]
        assert ("Quantum-inspired" in tags) == (p["kind"] == "optimizer"), p["package"]
        assert p["ecosystem"] in {t.lower() for t in tags}, p["package"]
    urls = [node.text for node in ET.parse(site / "sitemap.xml").iterfind(".//{*}loc")]
    assert {entry["guide"] for entry in lookup.values()} <= set(urls)
    assert len(urls) == len(set(urls)), "Duplicate sitemap entry"
    links = {}
    for url in urls:
        assert url.startswith(SITE + "/") and url.endswith("/"), url
        path = site / url.removeprefix(SITE + "/") / "index.html"
        page = Catalog()
        page.feed(path.read_text())
        assert page.canonical == [url], (url, page.canonical)
        assert page.h1 == 1 and not page.noindex, url
        links[url] = {urldefrag(urljoin(url, href)).url for href in page.hrefs}
    reached = {SITE + "/"}
    pending = list(reached)
    while pending:
        for target in (links[pending.pop()] & links.keys()) - reached:
            reached.add(target)
            pending.append(target)
    assert reached == links.keys(), ("Unreachable pages", sorted(links.keys() - reached))
    for href, tags in catalog.items.items():
        assert f"{SITE}/packages/{href}" in urls, href
        if href in rust:
            assert tags == {"Rust"}
    for path in (site / "answers").glob("*/index.html"):
        assert f"{SITE}/answers/{path.parent.name}/" in urls, path
    print(f"Verified {len(urls)} canonical sitemap pages.")
    print(f"Verified {len(released)} catalog entries and {len(rust)} Rust guide routes.")


if __name__ == "__main__":
    check(Path(sys.argv[1] if len(sys.argv) > 1 else "site"))
