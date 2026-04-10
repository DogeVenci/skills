# 股票专题

当任务主要围绕股票、板块、行业、个股基本面、热度、股东、估值、资金流向、龙虎榜或历史行情时，优先读这个文件。

## 适用范围

这类请求通常包括：

- 查询 A 股、港股、美股、北交所股票列表
- 获取个股历史行情、实时行情、分时数据
- 获取概念板块、行业板块及成份股
- 获取财务指标、股东数据、分红配股、融资融券、市场热度
- 获取 A 股、港股、美股实时行情快照
- 获取历史 K 线、分钟线、复权行情
- 获取个股财务报表与财务指标
- 获取个股、行业、概念的资金流向
- 获取龙虎榜详情、个股上榜统计、营业部与机构席位数据

## 典型工作流

### 先找股票代码

当用户只有中文名时，先从代码映射表入手。

```python
import akshare as ak

mapping = ak.stock_info_a_code_name()
target = mapping[mapping["name"].str.contains("宁德时代", na=False)]
print(target)
```

如果需要港股或美股，不要默认沿用 A 股接口，要重新确认市场。

### 实时行情快照

当用户要“当前”“今日盘面”“实时行情”时，优先选择实时行情接口。

AKShare 官方文档中常见对应能力包括：

- A 股实时行情：`stock_zh_a_spot_em`、`stock_sh_a_spot_em`、`stock_sz_a_spot_em`、`stock_bj_a_spot_em`
- 港股实时行情：`stock_hk_spot_em`
- 美股实时行情：`stock_us_spot_em`

### 历史 K 线

当用户要“日线”“周线”“月线”“历史 K 线”“分钟线”时，优先历史行情接口。

AKShare 官方文档中常见对应能力包括：

- A 股历史行情：`stock_zh_a_hist`
- A 股分钟级数据：`stock_zh_a_minute`
- 港股历史数据：`stock_hk_daily`
- 美股历史数据：`stock_us_daily`

典型流程：

```python
import akshare as ak

df = ak.stock_zh_a_hist(symbol="000001", period="daily", adjust="qfq")
print(df.head())
print(df.columns)
```

### 板块与行业优先走成份股路径

当用户说“新能源板块”“白酒行业”“证券板块”时：

1. 先找到板块列表
2. 再取板块成份股
3. 最后对成份股做筛选、排序、比较

不要一开始就手工维护股票名单。

## 常见任务拆解

### 个股走势

适合的输出：

- 历史行情表
- 区间收益率
- 振幅、成交量、换手率等派生指标

### 板块分析

适合的输出：

- 板块成份股列表
- 板块内涨跌幅排序
- 板块内估值或资金流比较

### 个股基本面与财务数据

适合的输出：

- 财务指标表
- 利润表、资产负债表、现金流量表
- 分红、股东户数、机构持股、限售解禁等专题表

AKShare 官方文档中常见财务数据能力包括：

- 利润表：`stock_lrb_em`
- 资产负债表：`stock_zcfz_em`
- 现金流量表：`stock_xjll_em`
- 财务指标与专题数据：沿股票数据文档中的财务与分析栏目继续细化

### 资金流向

适合的输出：

- 个股资金流
- 行业资金流
- 概念资金流
- 沪深港通资金流向汇总

AKShare 官方文档中常见对应能力包括：

- 个股资金流：`stock_fund_flow_individual`
- 行业资金流：`stock_fund_flow_industry`
- 概念资金流：`stock_fund_flow_concept`
- 沪深港通资金流向：`stock_hsgt_fund_flow_summary_em`

### 龙虎榜

适合的输出：

- 每日龙虎榜详情
- 个股上榜统计
- 营业部统计与排行
- 机构席位追踪与成交明细

AKShare 官方文档中常见对应能力包括：

- 龙虎榜详情：`stock_lhb_detail_em`
- 个股上榜统计：`stock_lhb_stock_statistic_em`
- 个股龙虎榜详情：`stock_lhb_stock_detail_em`
- 机构买卖统计：`stock_lhb_jgmmtj_em`
- 营业部详情与排行：`stock_lhb_yyb_detail_em`、`stock_lhb_yybph_em`
- 机构席位追踪：`stock_lhb_jgstatistic_em`

## 选择接口时的经验

- 用户要“列表”时，先找列表接口，不要先拉历史。
- 用户要“行业 / 概念 / 板块分析”时，先找成份股接口。
- 用户要“估值 / 财务 / 股东”时，优先专题表，不要只看行情接口。
- 用户要“资金流向”时，优先资金流专题接口，不要用成交额近似替代。
- 用户要“龙虎榜”时，优先龙虎榜专题接口，不要用涨停或异动榜单替代。
- 如果同一类历史行情存在多个来源，优先选择字段更稳定、文档更清晰的接口。

## 常见命名模式

股票相关接口经常带这些片段：

- `stock_info_*`：股票列表、代码名称映射、基础资料
- `stock_zh_a_*`：A 股相关
- `stock_hk_*`：港股相关
- `stock_us_*`：美股相关
- `stock_board_*`：板块、行业、概念
- `stock_financial_*` 或财务专题命名：财务报表、指标、分析表
- `stock_fund_flow_*`：资金流向
- `stock_lhb_*`：龙虎榜

看到函数名时，先拆市场，再拆对象，再拆数据形态。

## 需要额外确认的点

- 市场：A 股、港股、美股是否混淆
- 复权方式：前复权、后复权、不复权
- 粒度：日频、周频、月频、分钟
- 财务表类型：利润表、资产负债表、现金流量表
- 目标输出：只是取数，还是还要排序、可视化、对比

## 推荐与其他文档联动

- 还没确定接口名或 symbol -> [search.md](./search.md)
- 已经拿到股票数据，准备做横向 / 纵向比较 -> [compare.md](./compare.md)
