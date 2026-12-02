import glob
import os
import re

# Collect all text from app/ and tests/
corpus = []
for ext in ("*.py", "*.html", "*.css", "*.js", "*.json", "*.txt", "*.xml"):
    for p in glob.glob(f"app/**/{ext}", recursive=True) + glob.glob(f"tests/**/{ext}", recursive=True):
        try:
            corpus.append(open(p, encoding="utf-8", errors="ignore").read())
        except Exception:
            pass
all_text = "\n".join(corpus)

# Scan every file in app/static/
unused = []
used = []
for root, _, files in os.walk("app/static"):
    for fn in files:
        full = os.path.join(root, fn).replace("\\", "/")
        rel = full.replace("app/static/", "")
        # Check if exact rel path or filename is referenced anywhere in app/ or tests/
        if f"/static/{rel}" in all_text or fn in all_text:
            used.append((full, os.path.getsize(full)))
        else:
            unused.append((full, os.path.getsize(full)))

print(f"USED static files: {len(used)} ({sum(s for _, s in used)/1024/1024:.2f} MB)")
print(f"UNUSED static files: {len(unused)} ({sum(s for _, s in unused)/1024/1024:.2f} MB)")
for f, s in sorted(unused):
    print(f"  UNUSED: {s/1024:7.1f} KB  {f}")

