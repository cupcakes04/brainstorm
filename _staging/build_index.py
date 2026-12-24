#!/usr/bin/env python3
"""Rebuild the folder indexes. Run from anywhere: python3 _staging/build_index.py

Each folder's summary is the first plain line of its README.md.
Only the text between the index markers is rewritten.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPICS = ["engineering", "science", "society", "art"]
START, END = "<!-- index:start -->", "<!-- index:end -->"


def summary(folder):
    readme = folder / "README.md"
    if readme.exists():
        for line in readme.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith(("#", ">", "-", "<!--", "|")):
                return line
    return "(no summary yet)"


def subfolders(folder):
    return sorted(p for p in folder.iterdir() if p.is_dir() and p.name[0] not in "._")


def write_index(folder, children):
    readme = folder / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.exists() else f"# {folder.name}\n"
    lines = [f"- [{c.name}]({c.name}/): {summary(c)}" for c in children]
    block = "\n".join([START, *(lines or ["Nothing here yet."]), END])
    if START in text and END in text:
        before, rest = text.split(START, 1)
        text = before + block + rest.split(END, 1)[1]
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    readme.write_text(text, encoding="utf-8", newline="\n")


def walk(folder, depth):
    children = subfolders(folder)
    for child in children:
        walk(child, depth + 1)
    # Topics and subtopics always get an index; idea folders only if they have subfolders.
    if depth <= 1 or children:
        write_index(folder, children)


for name in TOPICS:
    walk(ROOT / name, 0)
write_index(ROOT, [ROOT / name for name in TOPICS])
