import glob
import os
import shutil

PROTECTED_ROOT_DIRS = {"app", "data", "Images _use _for_websites", "scripts", "tests", "venv", ".pytest_cache"}
UNUSED_ROOT_DIRS = ["dist", "extracted_content", "extracted_images", "screenshots", "video"]

deleted_files = []
deleted_dirs = []
freed_bytes = 0

# 1. Delete unused root folders
for d in UNUSED_ROOT_DIRS:
    if os.path.isdir(d) and d not in PROTECTED_ROOT_DIRS:
        sz = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
        shutil.rmtree(d)
        deleted_dirs.append(d)
        freed_bytes += sz

# 2. Delete temporary/screenshot/draft files in project root
for pattern in ("*.png", "*.jpg", "*.jpeg", "*.avif", "*.webp", "*.pdf"):
    for p in glob.glob(pattern):
        if os.path.isfile(p):
            freed_bytes += os.path.getsize(p)
            os.remove(p)
            deleted_files.append(p)

# 3. Delete verified unreferenced files inside app/static/
corpus = []
for ext in ("*.py", "*.html", "*.css", "*.js", "*.json", "*.txt", "*.xml"):
    for p in glob.glob(f"app/**/{ext}", recursive=True) + glob.glob(f"tests/**/{ext}", recursive=True):
        try:
            corpus.append(open(p, encoding="utf-8", errors="ignore").read())
        except Exception:
            pass
all_text = "\n".join(corpus)

for root, _, files in os.walk("app/static"):
    for fn in files:
        full = os.path.join(root, fn).replace("\\", "/")
        rel = full.replace("app/static/", "")
        if f"/static/{rel}" not in all_text and fn not in all_text:
            freed_bytes += os.path.getsize(full)
            os.remove(full)
            deleted_files.append(full)

# 4. Remove empty folders under app/static/
for root, dirs, files in os.walk("app/static", topdown=False):
    if not dirs and not files:
        os.rmdir(root)
        deleted_dirs.append(root.replace("\\", "/"))

print(f"DELETED_DIRS ({len(deleted_dirs)}): {deleted_dirs}")
print(f"DELETED_FILES ({len(deleted_files)})")
print(f"TOTAL_FREED: {freed_bytes / (1024 * 1024):.2f} MB")
print(f"PROTECTED_EXISTS (Images _use _for_websites): {os.path.isdir('Images _use _for_websites')}")

