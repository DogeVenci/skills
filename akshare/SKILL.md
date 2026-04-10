---
name: akshare
description: 用 AKShare 处理金融数据任务。适用于实时行情、历史 K 线、宏观数据、财务数据、板块行业分析、资金流向、龙虎榜、基金、期货、黄金原油、加密货币等场景。使用时先确认 AKShare 可用，再写并运行 Python 脚本获取真实结果，最后根据结果回答；不要凭记忆或猜测作答。
---

# AKShare

这个 Skill 的目标很简单：

1. 找到合适的 AKShare 接口
2. 写脚本实际执行
3. 读取真实结果
4. 再回答用户

## 先做什么

按这个顺序做：

1. 先确认 `akshare` 可用。
2. 把用户问题翻译成数据问题。
3. 选接口。
4. 写脚本。
5. 运行脚本。
6. 读结果再回答。

## 运行目录

默认使用项目内这两个目录：

- `./akshare_runtime/scripts/`
- `./akshare_runtime/output/`

把任务脚本写到 `scripts/`，把结果写到 `output/`。

## 核心规则

- 先执行，再回答。
- 先看真实返回，再解释字段。
- 不要没跑脚本就给“今天”“最新”“当前”的结果。
- 不要没看返回列就假设列名。
- 不要没确认 symbol 就默认唯一。
- 如果失败，明确说失败，不要拿猜测充当结果。

## 标准流程

### 1. 检查可用性

至少先确认：

```python
import akshare as ak
```

必要时运行 [scripts/smoke_test_akshare.py](./scripts/smoke_test_akshare.py)。

### 2. 选模块

- 取单份数据 -> [references/data.md](./references/data.md)
- 找接口 / symbol / 字段 -> [references/search.md](./references/search.md)
- 做多标的 / 多序列比较 -> [references/compare.md](./references/compare.md)

### 3. 选专题

- 股票、财务、板块、资金流、龙虎榜 -> [references/stocks.md](./references/stocks.md)
- 指数 -> [references/indices.md](./references/indices.md)
- 基金 -> [references/funds.md](./references/funds.md)
- 宏观 -> [references/macro.md](./references/macro.md)
- 期货、黄金、原油 -> [references/futures.md](./references/futures.md)
- 加密货币 -> [references/crypto.md](./references/crypto.md)
- 不知道从哪找 -> [references/doc-map.md](./references/doc-map.md)

### 4. 写脚本

脚本尽量满足：

- 文件名清楚
- 可重复运行
- 结果写到 `./akshare_runtime/output/`
- 输出 `json` 或 `csv`

### 5. 运行后检查

至少检查：

- 是否有数据
- 列名是什么
- 日期列是什么
- 数值列是否需要转换

## 回答规则

回答尽量按这个顺序：

1. 是否执行成功
2. 结果摘要
3. 关键依据
4. 限制或不确定性

如果没有真实结果，重点写失败原因和下一步，不要写主观结论。

## 一个最小示例

```python
from pathlib import Path
import json
import akshare as ak

out_dir = Path("akshare_runtime/output")
out_dir.mkdir(parents=True, exist_ok=True)

df = ak.stock_zh_a_spot_em()
payload = {
    "rows": len(df),
    "columns": df.columns.tolist(),
}

(out_dir / "result.json").write_text(
    json.dumps(payload, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
print(json.dumps(payload, ensure_ascii=False))
```

## 参考

- [references/doc-map.md](./references/doc-map.md)
- [references/data.md](./references/data.md)
- [references/search.md](./references/search.md)
- [references/compare.md](./references/compare.md)
- [references/stocks.md](./references/stocks.md)
- [references/indices.md](./references/indices.md)
- [references/funds.md](./references/funds.md)
- [references/macro.md](./references/macro.md)
- [references/futures.md](./references/futures.md)
- [references/crypto.md](./references/crypto.md)
- [references/examples.md](./references/examples.md)
