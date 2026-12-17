# -*- coding: utf-8 -*-
"""Publish the static site in website/ to a gh-pages branch.

Usage:
    python scripts/deploy_pages.py                    # push to origin's gh-pages branch
    python scripts/deploy_pages.py <repository-url>   # push to another repo (e.g. a public site repo)

Before deploying, build the book pages if content changed:
    python scripts/build_site.py

After pushing, enable GitHub Pages for the repository with source branch
`gh-pages` and folder `/` (Settings -> Pages, or via the GitHub API).
"""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "website"


def run(cmd, cwd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=str(cwd), check=True)


def main():
    if not (SITE / "read" / "index.html").exists():
        raise SystemExit("website/read/index.html not found. Run: python scripts/build_site.py")

    remote = sys.argv[1] if len(sys.argv) > 1 else "origin"
    if remote == "origin":
        remote_url = subprocess.check_output(
            ["git", "remote", "get-url", "origin"], cwd=str(ROOT), text=True
        ).strip()
    else:
        remote_url = remote

    with tempfile.TemporaryDirectory() as td:
        dst = Path(td) / "site"
        shutil.copytree(SITE, dst)
        run(["git", "init", "-b", "gh-pages"], dst)
        run(["git", "add", "-A"], dst)
        run(["git", "commit", "-m", "Deploy static website"], dst)
        run(["git", "-c", "http.version=HTTP/1.1", "push", "--force", remote_url, "gh-pages"], dst)

    print("Published website/ to", remote_url, "branch gh-pages")


if __name__ == "__main__":
    main()
