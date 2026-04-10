# Data 模块

当用户已经比较明确地知道想要什么数据，只是需要把需求落成正确的 AKShare 取数路径时，使用这个模块。

## 模块目标

把“取某类金融数据”的需求收敛成：

- 一个明确的 AKShare 接口
- 一组可执行的参数
- 一个最小验证步骤
- 一份可进入后续分析的干净 DataFrame

## 标准流程

1. 确认数据域。
2. 确认查询键。
3. 确认数据形态。
4. 确认时间范围。
5. 先取一个小样本。
6. 先看 schema，再做转换。
7. 只有在确认结构后再统一字段。

## 按数据域决策

### 股票

当需求涉及这些内容时，优先使用股票相关接口：

- A 股、港股、美股行情或历史走势
- 概念 / 行业 / 板块成份股
- 股东、估值、分红、融资融券、热度等

常见取数模式：

- 先列表，后历史
- 先板块，后成份
- 先基本面，后补行情

典型流程：

```python
import akshare as ak

stocks = ak.stock_info_a_code_name()
target = stocks.loc[stocks["name"] == "贵州茅台"].iloc[0]
hist = ak.stock_zh_a_hist(symbol=target["code"], period="daily", adjust="qfq")
print(hist.head())
print(hist.columns)
```

### 指数

当需求涉及这些内容时，优先使用指数相关接口：

- 基准指数表现
- 宽基或行业指数历史走势
- 指数成份股或指数实时快照

典型流程：

```python
import akshare as ak

df = ak.index_zh_a_hist(symbol="000300", period="daily")
print(df.head())
print(df.columns)
```

### 基金与 REITs

当需求涉及这些内容时，优先使用基金相关接口：

- 单位净值与累计净值
- 基金经理、规模、发行信息、持仓
- ETF 或 REITs 的历史与快照行情

常见流程：

- 先确认基金代码
- 拉取净值历史或报告表
- 统一日期和净值字段

### 期货与期权

当需求涉及这些内容时，优先使用衍生品相关接口：

- 交易所日度数据
- 合约元信息
- 持仓排名
- 期权序列或与标的联动的衍生品数据

常见流程：

- 先确认交易所和合约品种
- 先取合约列表或基础信息，再拉历史
- 显式保留合约代码、交易日期和合约月份

### 债券与宏观

当需求涉及这些内容时，优先使用债券 / 宏观相关接口：

- 收益率曲线
- 债券行情
- 通胀、GDP、PMI、就业、房地产、货币与信用指标

常见流程：

- 优先选择带发布日期和频率字段的接口
- 区分报告期和发布日期
- 保留单位和季节性相关信息

## 取数检查清单

面对任何新接口，都先做下面这组检查：

1. 先用一个窄范围输入试跑接口。
2. 打印 `head()`、`tail()`、`columns` 和 shape。
3. 检查日期是字符串、时间戳，还是报告标签。
4. 检查数值列里是否混有逗号、百分号或占位符。
5. 确认数据按日期是升序还是降序。
6. 确认结果是复权还是不复权，或是经调整还是原始值。

## 最小清洗模板

```python
import pandas as pd

df = df.copy()
if "日期" in df.columns:
    df["日期"] = pd.to_datetime(df["日期"])

for col in ["收盘", "开盘", "最高", "最低", "成交量", "成交额"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
```

## 默认好习惯

- 原始 DataFrame 放在 `raw_df`。
- 清洗后的结果放在 `df`。
- 关键标识列显式命名，比如 `symbol`、`fund_code`、`index_code`、`contract`。
- 把完整接口调用保留在脚本或 notebook 中，保证可复现。

## 何时离开这个模块

如果阻碍点在于 symbol 不明确、名称歧义、或根本不知道接口叫什么，转去 [search.md](./search.md)。

如果阻碍点不在取数，而在多份数据怎么对齐和比较，转去 [compare.md](./compare.md)。
