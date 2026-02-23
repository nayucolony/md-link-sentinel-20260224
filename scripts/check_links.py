#!/usr/bin/env python3
import re
import sys
import pathlib
import urllib.request
import urllib.error

URL_RE = re.compile(r"https?://[^)\s>\"]+")

def iter_md_files(root: pathlib.Path):
    for p in root.rglob("*.md"):
        if ".git" in p.parts:
            continue
        yield p

def extract_urls(text: str):
    return URL_RE.findall(text)

def is_ok(url: str, timeout=5):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "md-link-sentinel/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return 200 <= resp.status < 400
    except Exception:
        return False

def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    broken = []
    for md in iter_md_files(root):
        for i, line in enumerate(md.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            for url in extract_urls(line):
                if not is_ok(url):
                    broken.append((md, i, url))

    if broken:
        print("BROKEN LINKS:")
        for md, i, url in broken:
            print(f"- {md}:{i} {url}")
        sys.exit(1)

    print("OK: broken links not found")

if __name__ == "__main__":
    main()
