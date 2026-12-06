#!/usr/bin/env python3
"""Tiny line-based INI editor that keeps comments and unknown keys intact.

Usage:
  qtconfig.py get    FILE SECTION KEY
  qtconfig.py set    FILE SECTION KEY VALUE
  qtconfig.py remove FILE SECTION KEY
"""
from __future__ import annotations

import os
import sys
import tempfile


def read(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read().splitlines(keepends=True)


def write(path, lines):
    dirpath = os.path.dirname(path) or "."
    os.makedirs(dirpath, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".easysur-qt-", dir=dirpath)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.writelines(lines)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def section_bounds(lines, section):
    header = f"[{section}]"
    start = None
    for i, line in enumerate(lines):
        if line.strip() == header:
            start = i
            break
    if start is None:
        return None, None
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].lstrip().startswith("["):
            end = j
            break
    return start, end


def get(path, section, key):
    lines = read(path)
    start, end = section_bounds(lines, section)
    if start is None:
        return ""
    prefix = key + "="
    for line in lines[start + 1:end]:
        if line.strip().startswith(prefix):
            return line.split("=", 1)[1].strip()
    return ""


def set_key(path, section, key, value):
    lines = read(path)
    start, end = section_bounds(lines, section)
    if start is None:
        if lines and not lines[-1].endswith("\n"):
            lines[-1] += "\n"
        if lines and lines[-1].strip():
            lines.append("\n")
        lines.append(f"[{section}]\n")
        lines.append(f"{key}={value}\n")
        write(path, lines)
        return
    prefix = key + "="
    for i in range(start + 1, end):
        if lines[i].strip().startswith(prefix):
            lines[i] = f"{key}={value}\n"
            write(path, lines)
            return
    insert_at = end
    if insert_at > 0 and insert_at == len(lines) and not lines[-1].endswith("\n"):
        lines[-1] += "\n"
    lines.insert(insert_at, f"{key}={value}\n")
    write(path, lines)


def remove_key(path, section, key):
    lines = read(path)
    start, end = section_bounds(lines, section)
    if start is None:
        return
    prefix = key + "="
    kept = []
    for i, line in enumerate(lines):
        if start < i < end and line.strip().startswith(prefix):
            continue
        kept.append(line)
    write(path, kept)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    action = sys.argv[1]
    if action == "get" and len(sys.argv) == 5:
        print(get(sys.argv[2], sys.argv[3], sys.argv[4]))
    elif action == "set" and len(sys.argv) == 6:
        set_key(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    elif action == "remove" and len(sys.argv) == 5:
        remove_key(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
