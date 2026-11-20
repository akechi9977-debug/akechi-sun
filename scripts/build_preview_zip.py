import os, zipfile, shutil

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIST_DIR = os.path.join(REPO_ROOT, "dist")
ZIP_PATH = os.path.join(DIST_DIR, "akechi-site-preview.zip")

INCLUDE_ROOT_FILES = [
    "index.html",
    "404.html",
    "apple-touch-icon.png",
    "robots.txt",
    "sitemap.xml",
    "site.webmanifest"
]

INCLUDE_DIRS = ["ja", "en", "assets"]

def build():
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)

    print("Building dist/akechi-site-preview.zip...")
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        # Add root files
        for f in INCLUDE_ROOT_FILES:
            src = os.path.join(REPO_ROOT, f)
            if os.path.exists(src):
                zf.write(src, arcname=f)
                print(f"  + {f}")

        # Add directories
        for d in INCLUDE_DIRS:
            dir_src = os.path.join(REPO_ROOT, d)
            for root, _, files in os.walk(dir_src):
                for file in files:
                    if file.startswith("_temp"):
                        continue
                    full_p = os.path.join(root, file)
                    rel_p = os.path.relpath(full_p, REPO_ROOT)
                    zf.write(full_p, arcname=rel_p)
                    print(f"  + {rel_p}")

    size_kb = os.path.getsize(ZIP_PATH) / 1024
    print(f"\nDone! Created {ZIP_PATH} ({size_kb:.2f} KB)")

if __name__ == "__main__":
    build()
