#!/usr/bin/env python3
"""Build one Corect post (two images + caption) from specs/<id>.json.

Usage: python3 tools/make_post.py 002
Needs google-chrome (headless). Layouts live in tools/designs.py (spec field "style").
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from designs import STYLES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")


def render(html, png_path, workdir):
    page = os.path.join(workdir, "page.html")
    with open(page, "w", encoding="utf-8") as f:
        f.write(html)
    subprocess.run(
        ["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
         "--force-device-scale-factor=1", "--window-size=1080,1350",
         f"--screenshot={png_path}", f"file://{page}"],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def main():
    post_id = sys.argv[1]
    with open(os.path.join(ROOT, "specs", f"{post_id}.json"), encoding="utf-8") as f:
        spec = json.load(f)
    out_dir = os.path.join(ROOT, "posts", post_id)
    os.makedirs(out_dir, exist_ok=True)
    slides = STYLES[spec.get("style", "chat")](spec)
    with tempfile.TemporaryDirectory() as work:
        for name in os.listdir(ASSETS):
            os.symlink(os.path.join(ASSETS, name), os.path.join(work, name))
        for n, html in enumerate(slides, 1):
            png = os.path.join(work, f"{n}.png")
            render(html, png, work)
            Image.open(png).convert("RGB").save(os.path.join(out_dir, f"{n}.jpg"), quality=92)
    with open(os.path.join(out_dir, "caption.txt"), "w", encoding="utf-8") as f:
        f.write(spec["caption"].strip() + "\n")
    print("built", out_dir)


if __name__ == "__main__":
    main()
