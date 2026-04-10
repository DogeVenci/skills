#!/usr/bin/env python3
"""
按关键词搜索 AKShare 导出的函数。

示例:
    python .\akshare\scripts\find_akshare_interfaces.py macro cpi
    python .\akshare\scripts\find_akshare_interfaces.py stock board
"""

from __future__ import annotations

import argparse
import inspect
import sys


def load_akshare():
    try:
        import akshare as ak  # type: ignore
    except Exception as exc:  # pragma: no cover - environment dependent
        print(f"[ERROR] 导入 akshare 失败: {exc}", file=sys.stderr)
        print(
            "请先安装，例如: pip install akshare --upgrade",
            file=sys.stderr,
        )
        return None
    return ak


def iter_matches(ak, keywords: list[str]):
    lowered = [item.lower() for item in keywords]
    for name in sorted(dir(ak)):
        if name.startswith("_"):
            continue
        obj = getattr(ak, name)
        if not callable(obj):
            continue
        doc = inspect.getdoc(obj) or ""
        haystack = f"{name}\n{doc}".lower()
        if all(keyword in haystack for keyword in lowered):
            yield name, doc.splitlines()[0] if doc else ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="按函数名和 docstring 搜索 AKShare 导出函数。",
    )
    parser.add_argument("keywords", nargs="+", help="要匹配的关键词")
    args = parser.parse_args()

    ak = load_akshare()
    if ak is None:
        return 1

    matches = list(iter_matches(ak, args.keywords))
    if not matches:
        print("没有找到匹配项。")
        return 0

    for name, summary in matches:
        if summary:
            print(f"{name}: {summary}")
        else:
            print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
