#!/usr/bin/env python3
"""Link checker for this site (stdlib only).

Local references must exist. External URLs are requested with HEAD
(falling back to GET); 404/410 are failures, other statuses
(403/429/5xx/timeout, e.g. bot protection or rate limits) are warnings
so a temporary block does not turn the scheduled job red.
Use --local-only to skip external requests.
"""
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "404.html"]
UA = {"User-Agent": "oogamiyuta.github.io link checker"}


def refs():
    found = []
    for name in PAGES:
        text = (ROOT / name).read_text(encoding="utf-8")
        for ref in re.findall(r'(?:href|src)="([^"]+)"', text):
            found.append((name, ref))
    return found


def check_external(url):
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=20) as res:
                return res.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 501):
                continue
            return e.code
        except Exception:
            if method == "HEAD":
                continue
            return None
    return None


def main():
    local_only = "--local-only" in sys.argv
    failures = []
    seen_external = set()
    for page, ref in refs():
        if ref.startswith(("#", "mailto:")):
            continue
        if ref.startswith(("http://", "https://")):
            if local_only or ref in seen_external:
                continue
            seen_external.add(ref)
            status = check_external(ref)
            if status in (404, 410):
                print(f"FAIL {page}: {ref} -> {status}")
                failures.append(ref)
            elif status is not None and status < 400:
                print(f"OK   {page}: {ref} -> {status}")
            else:
                print(f"WARN {page}: {ref} -> {status} (not treated as broken)")
        else:
            target = ref.split("#")[0].split("?")[0]
            if not target:
                continue
            path = ROOT / target.lstrip("/")
            if target.endswith("/"):
                path = path / "index.html"
            if path.is_file():
                print(f"OK   {page}: {ref}")
            else:
                print(f"FAIL {page}: {ref} (missing local file)")
                failures.append(ref)
    if failures:
        print(f"\n{len(failures)} broken link(s)")
        return 1
    print("\nNo broken links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
