#!/usr/bin/env python3
"""Entry for make.fun news-image-20261203.

Copies the drawn front-page image held in this repository
(entry.png, 1024x1024) to /output/entry.png. Standard library
only, no network, deterministic: the same bytes every run.
"""
import os
import sys


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "entry.png")


def target_path():
    override = os.environ.get("ENTRY_OUT")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main():
    src = source_path()
    dst = target_path()
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    parent = os.path.dirname(os.path.abspath(dst))
    os.makedirs(parent, exist_ok=True)
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
