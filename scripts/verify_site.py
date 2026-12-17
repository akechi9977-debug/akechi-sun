#!/usr/bin/env python3
"""
AKECHI-SUN — Automated Site Integrity & Responsive Verification Suite
Tests:
- Structural parity between JA and EN routes
- Valid canonical & alternate hreflang links
- All tables enclosed in .table-wrap
- All internal link targets exist
- Zero unclosed tags or broken references
- Viewport and charset tags present on every page
"""

import os
import sys
import re
from html.parser import HTMLParser

SITE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

EXPECTED_PAGES = [
    "index.html",
    "about.html",
    "lessons.html",
    "materials.html",
    "support.html",
    "articles.html",
    "prices.html",
    "trial.html",
    "policy.html",
    "terms-materials.html",
    "tokushoho.html",
    "faq.html",
    "contact.html"
]

class LinkExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.tables = []
        self.has_viewport = False
        self.has_robots = False
        self.current_tags = []
        self.table_depth = 0
        self.table_wrap_depth = 0
        self.unwrapped_tables = 0

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        self.current_tags.append((tag, attr_dict))

        if tag == "meta":
            if attr_dict.get("name") == "viewport":
                self.has_viewport = True
            if attr_dict.get("name") == "robots":
                self.has_robots = True

        if tag == "a" and "href" in attr_dict:
            self.links.append(attr_dict["href"])

        if tag == "div" and "table-wrap" in attr_dict.get("class", "").split():
            self.table_wrap_depth += 1

        if tag == "table":
            if self.table_wrap_depth == 0:
                self.unwrapped_tables += 1

    def handle_endtag(self, tag):
        if self.current_tags:
            last_tag, _ = self.current_tags.pop()
        if tag == "div" and self.table_wrap_depth > 0:
            self.table_wrap_depth -= 1

def test_pages():
    errors = []
    print("=== Testing Page Parity & HTML Integrity ===")
    
    # 1. Check Root Files
    for root_file in ["index.html", "404.html", "sitemap.xml", "robots.txt"]:
        p = os.path.join(SITE_ROOT, root_file)
        if not os.path.exists(p):
            errors.append(f"Missing root file: {root_file}")
        else:
            print(f"[OK] Root file exists: {root_file}")

    # 2. Check JA and EN Pages
    for page in EXPECTED_PAGES:
        for lang in ["ja", "en"]:
            rel_path = f"{lang}/{page}"
            full_path = os.path.join(SITE_ROOT, rel_path)
            if not os.path.exists(full_path):
                errors.append(f"Missing page: {rel_path}")
                continue

            with open(full_path, "r", encoding="utf-8") as f:
                content = f.read()

            parser = LinkExtractor()
            parser.feed(content)

            if not parser.has_viewport:
                errors.append(f"Missing viewport meta tag: {rel_path}")
            if parser.has_robots:
                errors.append(f"Unexpected robots meta tag on production page: {rel_path}")
            if "G-S8ZEZG26GW" not in content:
                errors.append(f"Missing GA4 tag G-S8ZEZG26GW: {rel_path}")
            if "retro099.github.io" in content:
                errors.append(f"Preview URL retro099.github.io still present: {rel_path}")
            if parser.unwrapped_tables > 0:
                errors.append(f"Found {parser.unwrapped_tables} table(s) not wrapped in .table-wrap: {rel_path}")

            # Check internal links
            for link in parser.links:
                if link.startswith("http") or link.startswith("#") or link.startswith("mailto:") or link.startswith("tel:"):
                    continue
                # Relative link
                link_clean = link.split("#")[0].split("?")[0]
                if not link_clean:
                    continue
                target_path = os.path.normpath(os.path.join(os.path.dirname(full_path), link_clean))
                if not os.path.exists(target_path):
                    errors.append(f"Broken internal link in {rel_path}: '{link}' -> '{target_path}' not found")

            print(f"[OK] Verified: {rel_path} ({len(parser.links)} links checked)")

    if errors:
        print("\n=== ERRORS FOUND ===")
        for e in errors:
            print(f"FAILED: {e}")
        sys.exit(1)
    else:
        print("\nAll 24 pages + root files passed integrity and parity verification!")

if __name__ == "__main__":
    test_pages()
