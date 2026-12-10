#!/usr/bin/env python3
"""
AKECHI-SUN — Automated Multi-Target Publisher & Distribution Script
Handles systemic URL replacement, search engine indexing directives (robots.txt),
dynamic/static 404 fallback routing, and clean artifact staging.

Usage:
  python scripts/publish.py --target preview
  python scripts/publish.py --target production --base-url "https://akechi-sun.jp/"
"""

import os
import sys
import shutil
import argparse
import re

PLACEHOLDER_URL = "https://retro099.github.io/akechi-site/"
PREVIEW_URL = "https://retro099.github.io/akechi-preview/"

def parse_args():
    parser = argparse.ArgumentParser(description="Publish AKECHI-SUN website")
    parser.add_argument("--target", choices=["preview", "production"], default="preview",
                        help="Target deployment environment (default: preview)")
    parser.add_argument("--base-url", default=None,
                        help="Base URL for production (required if target is production)")
    parser.add_argument("--src", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..")),
                        help="Source repository directory")
    parser.add_argument("--dest", default=None,
                        help="Destination directory (default: ../akechi-preview for preview)")
    parser.add_argument("--cname", default=None,
                        help="Optional custom domain for GitHub Pages CNAME file (production only)")
    return parser.parse_args()

def main():
    args = parse_args()
    src_dir = os.path.abspath(args.src)
    
    if args.target == "preview":
        base_url = PREVIEW_URL
        dest_dir = os.path.abspath(args.dest) if args.dest else os.path.abspath(os.path.join(src_dir, "..", "akechi-preview"))
    else:
        if not args.base_url:
            print("ERROR: --base-url is required when --target is production")
            sys.exit(1)
        base_url = args.base_url if args.base_url.endswith("/") else args.base_url + "/"
        dest_dir = os.path.abspath(args.dest) if args.dest else os.path.abspath(os.path.join(src_dir, "dist", "production-build"))

    print(f"=== AKECHI-SUN Publisher ===")
    print(f"Target:      {args.target}")
    print(f"Base URL:    {base_url}")
    print(f"Source:      {src_dir}")
    print(f"Destination: {dest_dir}")

    # Ensure dest_dir exists
    os.makedirs(dest_dir, exist_ok=True)

    # 1. Copy static assets directories
    for d in ['assets', 'ja', 'en']:
        src_sub = os.path.join(src_dir, d)
        dst_sub = os.path.join(dest_dir, d)
        if os.path.exists(dst_sub):
            shutil.rmtree(dst_sub)
        shutil.copytree(src_sub, dst_sub)

    # 2. Copy root files
    root_files = ['index.html', '404.html', 'robots.txt', 'sitemap.xml', 'site.webmanifest', 'apple-touch-icon.png']
    for rf in root_files:
        src_f = os.path.join(src_dir, rf)
        dst_f = os.path.join(dest_dir, rf)
        if os.path.exists(src_f):
            shutil.copy2(src_f, dst_f)

    # 3. Create or update README.md
    if args.target == "preview":
        with open(os.path.join(dest_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write("Preview of a draft website. Not final.\n")

    # 4. Process all HTML files in destination
    html_files = [os.path.join(dest_dir, 'index.html'), os.path.join(dest_dir, '404.html')]
    for sub in ['ja', 'en']:
        for root, _, files in os.walk(os.path.join(dest_dir, sub)):
            for f in files:
                if f.endswith('.html'):
                    html_files.append(os.path.join(root, f))

    for hf in html_files:
        with open(hf, 'r', encoding='utf-8') as f:
            content = f.read()

        # Systemic URL replacement
        content = content.replace(PLACEHOLDER_URL, base_url)
        content = content.replace("https://retro099.github.io/akechi-site", base_url.rstrip("/"))

        if args.target == "production":
            # Remove PREVIEW-ONLY noindex tags for launch
            content = re.sub(r'<!-- PREVIEW-ONLY: remove at launch -->\s*', '', content)
            content = re.sub(r'<meta name="robots" content="noindex, nofollow">\s*', '', content)

        # 404.html special handling for robust no-JS and subpath loading
        if os.path.basename(hf) == '404.html':
            if args.target == "preview":
                # Ensure static fallback links use absolute paths to /akechi-preview/
                content = content.replace('href="assets/css/style.css"', 'href="/akechi-preview/assets/css/style.css"')
                content = content.replace('href="assets/img/favicon.svg"', 'href="/akechi-preview/assets/img/favicon.svg"')
                content = content.replace('href="assets/img/apple-touch-icon.png"', 'href="/akechi-preview/assets/img/apple-touch-icon.png"')
                content = content.replace('href="site.webmanifest"', 'href="/akechi-preview/site.webmanifest"')
                for p in ['index.html', 'ja/index.html', 'en/index.html', 'ja/lessons.html', 'ja/materials.html', 'ja/support.html', 'ja/prices.html', 'ja/trial.html', 'ja/about.html', 'ja/faq.html', 'ja/policy.html', 'ja/contact.html', 'ja/terms-materials.html', 'ja/tokushoho.html']:
                    content = content.replace(f'href="{p}"', f'href="/akechi-preview/{p}"')
            else:
                # Production uses domain root paths
                content = content.replace('href="assets/css/style.css"', 'href="/assets/css/style.css"')
                content = content.replace('href="assets/img/favicon.svg"', 'href="/assets/img/favicon.svg"')
                content = content.replace('href="assets/img/apple-touch-icon.png"', 'href="/assets/img/apple-touch-icon.png"')
                content = content.replace('href="site.webmanifest"', 'href="/site.webmanifest"')
                for p in ['index.html', 'ja/index.html', 'en/index.html', 'ja/lessons.html', 'ja/materials.html', 'ja/support.html', 'ja/prices.html', 'ja/trial.html', 'ja/about.html', 'ja/faq.html', 'ja/policy.html', 'ja/contact.html', 'ja/terms-materials.html', 'ja/tokushoho.html']:
                    content = content.replace(f'href="{p}"', f'href="/{p}"')

        with open(hf, 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)

    # 5. Process sitemap.xml
    sitemap_path = os.path.join(dest_dir, "sitemap.xml")
    if os.path.exists(sitemap_path):
        with open(sitemap_path, 'r', encoding='utf-8') as f:
            s_content = f.read()
        s_content = s_content.replace(PLACEHOLDER_URL, base_url)
        with open(sitemap_path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(s_content)

    # 6. Process robots.txt & optional CNAME
    robots_path = os.path.join(dest_dir, "robots.txt")
    with open(robots_path, 'w', encoding='utf-8', newline='\n') as f:
        if args.target == "preview":
            f.write("User-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {base_url}sitemap.xml\n")

    if args.target == "production" and args.cname:
        cname_path = os.path.join(dest_dir, "CNAME")
        with open(cname_path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(args.cname.strip() + "\n")

    print(f"Build complete. All files written to: {dest_dir}")

if __name__ == "__main__":
    main()
