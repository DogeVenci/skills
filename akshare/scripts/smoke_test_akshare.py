#!/usr/bin/env python3
"""
快速检查 akshare 是否可导入，以及少量常见接口是否能正常调用。

示例:
    python .\akshare\scripts\smoke_test_akshare.py
    python .\akshare\scripts\smoke_test_akshare.py --only import stock-map
"""

from __future__ import annotations

import argparse
import traceback


CHECKS = {
    "import": ("导入 akshare", None),
    "stock-map": ("A 股代码名称映射", "stock_info_a_code_name"),
    "index-hist": ("指数历史接口对象存在", "index_zh_a_hist"),
    "fund-open": ("基金接口对象存在", "fund_open_fund_info_em"),
    "macro-cn": ("中国宏观接口对象存在", "macro_china_cpi"),
}


def run_import_check():
    import akshare as ak  # type: ignore

    return ak


def run_callable_exists_check(ak, attr_name: str):
    obj = getattr(ak, attr_name, None)
    if obj is None:
        raise AttributeError(f"未找到属性: {attr_name}")
    if not callable(obj):
        raise TypeError(f"属性存在但不可调用: {attr_name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="快速检查 akshare 安装和基础接口可用性。")
    parser.add_argument(
        "--only",
        nargs="*",
        default=[],
        help="只运行指定检查，例如: --only import stock-map",
    )
    args = parser.parse_args()

    selected = args.only or list(CHECKS.keys())
    unknown = [name for name in selected if name not in CHECKS]
    if unknown:
        print(f"[ERROR] 未知检查项: {', '.join(unknown)}")
        print(f"可用检查项: {', '.join(CHECKS)}")
        return 1

    failures = 0
    ak = None

    for name in selected:
        label, attr_name = CHECKS[name]
        try:
            if name == "import":
                ak = run_import_check()
            else:
                if ak is None:
                    ak = run_import_check()
                run_callable_exists_check(ak, attr_name)
            print(f"[OK] {name}: {label}")
        except Exception as exc:  # pragma: no cover - environment dependent
            failures += 1
            print(f"[FAIL] {name}: {label}")
            print(f"  原因: {exc}")
            print(traceback.format_exc(limit=1).strip())

    if failures:
        print(f"\n共 {failures} 项检查失败。")
        return 1

    print("\n全部检查通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
