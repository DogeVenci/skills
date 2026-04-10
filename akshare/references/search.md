# Search 模块

当用户还不知道准确的 AKShare 接口、symbol 或参数组合时，使用这个模块。

## 模块目标

把模糊需求收敛成明确的接口调用，而不是凭印象乱猜。

典型需求：

- “AKShare 里哪个接口能查这个”
- “我只知道中文名，怎么拿 code”
- “哪个 symbol 对应这个指数”
- “我应该用 spot 还是 hist”
- “这个函数返回的列是什么意思”

## 搜索策略

按这个顺序排查：

1. 先按数据域从 [doc-map.md](./doc-map.md) 缩小范围。
2. 再按数据形态筛选：列表、快照、历史、分钟、报告、成份、排行。
3. 再从函数名里找市场和上游来源线索。
4. 如果本地安装了 AKShare，用 [../scripts/find_akshare_interfaces.py](../scripts/find_akshare_interfaces.py) 搜函数名和 docstring。
5. 只有在候选范围缩小后，才去读示例代码或试跑样例调用。

## 函数命名经验

AKShare 函数名通常自带结构信息：

- 市场或地区：`zh`、`hk`、`us`
- 资产类别：`stock`、`index`、`fund`、`futures`、`bond`、`macro`
- 数据形态：`spot`、`hist`、`minute`、`em`、`sina`、`tx`
- 作用范围：`board`、`industry`、`concept`、`info`、`report`、`rank`

从左到右读函数名，提取这几层信息：

- 它处理的对象是什么
- 它属于哪个市场
- 它是快照还是历史
- 它依赖哪个上游来源

## 按查找问题拆解

### 只有中文公司名或基金名

先找列表接口或 code-name 映射接口，再本地筛选。

常见模式：

```python
import akshare as ak

mapping = ak.stock_info_a_code_name()
result = mapping[mapping["name"].str.contains("平安银行", na=False)]
print(result)
```

如果匹配出多行：

- 先尝试精确匹配
- 再判断用户指的是 A 股、港股、美股、基金还是指数

### 只有板块名或行业名

先找对应板块列表，再取成份股。

常见路径：

- 概念板块 -> 概念成份股
- 行业板块 -> 行业成份股

### 只有宏观主题

先把主题拆成：

- 地区
- 指标族
- 频率
- 是否受发布日期影响

再去对应宏观栏目下找接口。

## 参数选择规则

这些参数尽量显式传，不要盲用默认值：

- `symbol`
- `period`
- `adjust`
- 开始和结束日期
- 交易所或市场
- 报告期与交易日期

如果文档支持多个周期，优先这样选：

- 大多数比较和回测场景优先 `daily`
- 只有明确需要盘中行为时才用分钟数据
- 只有当企业行为中性很重要时才优先不复权数据

## 字段与 schema 探查

当用户问“这个接口返回列是什么意思”时：

1. 用一个很小的样本调用接口。
2. 打印列名。
3. 结合数据域和单位推断字段语义。
4. 如果仍有歧义，明确写出不确定性，不要假装确定。

常用检查片段：

```python
print(df.columns.tolist())
print(df.head(3).to_dict(orient="records"))
```

## 本地函数搜索脚本

如果环境里已经安装 `akshare`，优先使用：

```powershell
python .\akshare\scripts\find_akshare_interfaces.py board member
python .\akshare\scripts\find_akshare_interfaces.py macro cpi
python .\akshare\scripts\find_akshare_interfaces.py etf hist
```

这个脚本会搜索 AKShare 导出的可调用对象及其 docstring。先用它缩小候选范围，再打开文档或写代码。

## 结束条件

当你已经拿到下面这些结果时，就可以离开这个模块：

- 一到两个可信候选接口
- 已确认的查询键格式
- 一组最小可运行参数

然后根据任务转去 [data.md](./data.md) 继续取数，或转去 [compare.md](./compare.md) 做多序列分析。
