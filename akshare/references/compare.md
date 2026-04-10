# Compare 模块

当需求需要对多个 symbol、基金、指数、行业、合约或宏观序列做相对分析时，使用这个模块。

## 模块目标

把多份 AKShare 数据整理成一张可比较的结果表，并明确说明对齐规则。

## 比较类型

### 横截面对比

适用于：

- 同日估值比较
- 最新持仓比较
- 板块或行业排名
- 基金经理或产品排行榜

核心要求：

- 对齐到同一个观察日期

### 时间序列对比

适用于：

- 累计收益比较
- 价差与比值分析
- 回撤比较
- 滚动相关性
- 宏观指标与市场走势对比

核心要求：

- 对齐到相同的时间频率

### 事件或报告对比

适用于：

- 季度财报比较
- 宏观发布日期比较
- 财报季对比

核心要求：

- 区分事件日期、发布日期和报告期

## 标准流程

1. 分别获取每份数据。
2. 标准化标识列、日期列和数值列。
3. 把可比较指标重命名到统一 schema。
4. 按 join key 对齐。
5. 合并后检查缺失值。
6. 只有在对齐成功后才计算派生指标。

## 标准列建议

合并后的中间表尽量统一成这些列：

- `series_id`：代码里使用的稳定标识
- `series_name`：可读名称
- `date`：标准化后的时间戳
- `value`：当前被比较的指标值
- `source`：使用的 AKShare 接口
- `metric`：语义化指标名，例如 `close`、`nav`、`pe_ttm`、`cpi_yoy`

如果最终需要宽表，先把长表验证通过后再 `pivot`。

## 对齐规则

### 日期对齐

- 所有日期列统一用 `pd.to_datetime`。
- 在计算收益率或滚动窗口前先按时间升序排序。
- 显式决定使用 `inner join`、`left join` 还是 `outer join`。
- 在最终回答里说明 join 规则。

推荐默认策略：

- 绩效比较 -> 按交易日做 `inner join`
- 覆盖范围比较 -> `outer join` 并补缺失摘要
- 宏观对市场 -> 先重采样到统一频率

### 频率对齐

不要把日频市场数据直接和月频宏观数据硬比较，先做重采样。

常见处理方式：

- 日频转月频：取月末最后一个观测值
- 周频转月频：取月末最后一个观测值
- 月频转日频：只有在分析逻辑允许时才前向填充

### 单位对齐

在排序或画图前先统一单位：

- 百分比与小数
- 亿元 / 十亿元与原始货币值
- 累计净值与单位净值
- 复权价与不复权价

## 比较模板

### 多指数收盘价对比

```python
import pandas as pd

frames = []
for symbol, name in [("000300", "CSI300"), ("000905", "CSI500")]:
    temp = ak.index_zh_a_hist(symbol=symbol, period="daily").copy()
    temp["date"] = pd.to_datetime(temp["日期"])
    temp["value"] = pd.to_numeric(temp["收盘"], errors="coerce")
    temp["series_id"] = symbol
    temp["series_name"] = name
    temp["metric"] = "close"
    frames.append(temp[["date", "series_id", "series_name", "metric", "value"]])

panel = pd.concat(frames, ignore_index=True)
wide = panel.pivot(index="date", columns="series_name", values="value").dropna()
```

### 最新快照排名

```python
df = df.copy()
df["date"] = pd.to_datetime(df["date"])
latest = df.sort_values("date").groupby("series_id", as_index=False).tail(1)
ranked = latest.sort_values("value", ascending=False)
```

## 质量检查

输出结果前确认：

1. 所有被比较的序列都对应同一语义指标。
2. 所有日期都处在一致的时区和频率假设下。
3. 所有数值列都已经转成数值类型。
4. 合并后的缺失值是被理解并记录过的。
5. 如果混用了多个接口，已经注明了来源差异。

## 解释规则

- 区分“绝对值水平比较”和“收益率比较”。
- 区分“原始值”和“归一化后的指数值”。
- 如果做了 rebasing，要说明基准日期和基准值。
- 如果某条序列起始更晚，要说明实际重叠区间。

## 何时离开这个模块

如果真正的问题仍然是接口没找准，回到 [search.md](./search.md)。

如果比较失败的根因是底层数据没有取对或洗干净，回到 [data.md](./data.md)。
