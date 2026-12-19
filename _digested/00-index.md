# `_digested` — awesome-dsh-plugin 消化

> 站位声明:我是**评估者**,不是贡献者。关心的是这东西有什么用、生态长什么样、数据可不可信——不学怎么投稿、不复刻它的门禁。本目录的结构就按这个视角组织。

**产品**:DSH = DeepSeek Harness(`deepseek-ai/deepseek-harness`,官方开源 agent 框架,"一切皆插件");本仓库是它的社区插件目录,`dsh plugin add` 安装制。
**审计基线**:`main@edb224dca`(2026-12-19;**Sync 0009** 同步记录见 [`_change_log/`](./_change_log/00-index.md))。生态结构统计已按 **16390 条 / 15788 个唯一仓库**重算(`census.py` 修复英文撇号与块标量解析后 0 失败,中英文描述实为 **100.0%**);本轮上游源码有大规模实质 diff——**双源 30 天下载合并**(`probe-downloads.mjs` + `download-window.mjs` 合并 `npmjs.org` + `npmmirror`)、**站点原创编辑与 SEO/AdSense 治理大改版**(`build-site.mjs` 1325→1795 行,`site/` 顶层 7→11 文件,新增 10 篇双语原创指南、8 个旗舰分类导语、`isIndexablePlugin` `stars>=15 || dl>=5000` 门控、AdSense 收窄至原创页且 `/p/` 零广告、`/p/` 第一方能力审计面板与 `?stack=` 装机单、`check-site-health.mjs` 改读 `/catalog.json`)、`build-site.yml` 补 `screenshots-v1-` 独立缓存(`#22117`)、`contributing.md` 补 24h 冷却期与 `allowBuilds`(`#21964`,门禁判据连续第四轮零改动),以及 `#2976` decay 清退 −64 条失效条目。七个专题全部复核完毕(六个已核验,`readme-pipeline` 无对应 diff);**2026-12-19 三层实时探针已全量刷新**(`live-2026-12-19`、`radar-0008` 补采、`radar-0009`、`stars-2026-12-19` 覆盖 **15652/15788 = 99.1%**),口径见 [`_method/02`](./_method/02-anchor-metrics.md)。

## 读法(三站)

> **只关心当前动向与干货的外部读者**:从 [`_view/`](_view/README.md) 进——①什么冒出来了、②哪里热闹、③热闹领域里谁说了算、④[**干货与借鉴总索引**](_view/04-leverage.md)(逻辑收口 `view_*` 源码/参考卡与 `_leverage/` 四册);再往下是领域册 `view_<领域>/`(类目大册 + 跨域专题)→ 子分类 `view_<领域>/<子分类>/` → 单卡 `NN-<slug>.md`。前三块板每轮同步后覆盖式重建,`04-leverage.md` 按新机制增量更新,规则见本目录 [AGENTS.md](AGENTS.md)。

### 可视化导航(九领域)

每张 `plugin-map.svg` 由 [`_view/svggen.py`](_view/svggen.py) 从单卡 frontmatter + live/stars 快照自动生成,采用读者优先的**三层布局**(无旧版底部声量横条):① **深色头部**(领域名 + 卡数 + 数据截止 + 头部星标);② **Top 3 锚行**(按实测星标排序,大字号星数 + 价值短语 + 指标,点击跳单卡);③ **子分类双列泳道**(彩色左轨 + 紧凑卡:状态词 / 证据章 / `边` 车星标 / `实` 时星标 / 单源 npm 下载 / 第三方扩散候选,点击跳单卡或子分类 README)。**选型先看卡内「状态」「代价与边界」;图只负责导航,不替代文字。** 红色状态词(`弃用/冻结/停更/需注意`)只作参考,不建议新装;未标状态 = 活跃/可用。

| 领域 | 图谱 | 卡数 |
|------|------|------|
| browser | [plugin-map.svg](view_browser/plugin-map.svg) | 3 |
| memory | [plugin-map.svg](view_memory/plugin-map.svg) | 8 |
| model | [plugin-map.svg](view_model/plugin-map.svg) | 3 |
| personal_agent | [plugin-map.svg](view_personal_agent/plugin-map.svg) | 14 |
| proactive_agent | [plugin-map.svg](view_proactive_agent/plugin-map.svg) | 7 |
| session | [plugin-map.svg](view_session/plugin-map.svg) | 8 |
| tools | [plugin-map.svg](view_tools/plugin-map.svg) | 10 |
| ui | [plugin-map.svg](view_ui/plugin-map.svg) | 13 |
| workflow | [plugin-map.svg](view_workflow/plugin-map.svg) | 8 |

> 注:上表卡数与 [`_data/summary.json`](_data/summary.json) 强校验对齐(共 9 册 **74 张卡**:71 张 ★★★ 源码卡 + 3 张 ★★ 开源标杆参考卡,全部配齐 11 节与源码架构图)。

### 第一站 · [`ecosystem/`](./ecosystem/00-map.md) — 生态全景(主轴)

回答"这里头有什么、结构如何变化":

| 文件 | 回答什么 |
|------|----------|
| [00-map](./ecosystem/00-map.md) | 全景导读 + Sync 0009 更新后的 **16390 条 / 15788 仓**结构基线、全库实时星标(99.1%)与双层下载/能力时效说明 |
| [01-scenario-taxonomy](./ecosystem/01-scenario-taxonomy.md) | **按场景分**:16390 条下 23 类逐类透视 → 重聚十一个场景带("做壳" vs "做增强")+ 新队列(12798 条)漂移 |
| [02-tech-landscape](./ecosystem/02-tech-landscape.md) | **按技术分**:34 个技术标签(16390 基线,9 个破千)、模型提及、HTTP 路由无鉴权披露(1030/1179 条)与 `/p/` 能力披露 |
| [03-growth-maturity](./ecosystem/03-growth-maturity.md) | 演化节奏与作者结构(16390 基线,10414 owners / Gini 0.316)+ **2026-12-19 全库实时星标分布与 Top 15(总榜/原生榜)** |
| [04-value-trend](./ecosystem/04-value-trend.md) | 2026-12-19 全库星标与 Tier 1/3 实时下载截面 + 2026-09-12 历史全量下载边界 + 0009 治理拐点 |

数字全部可重跑复现:`python3 _digested/ecosystem/census.py`(标准库);实时星标与卡片下载走三层分层探针 [`live_probe.py`](./ecosystem/live_probe.py) + [`radar_probe.py`](./ecosystem/radar_probe.py)(方法见 [`_method/02`](./_method/02-anchor-metrics.md),历史全量管线见 [`_method/01`](./_method/01-fresh-probe.md))。

### 第二站 · [`mechanics/00-map.md`](./mechanics/00-map.md) — 机制速览(一页)

只回答评估要用的三个问题:名单数据可信吗 / 会不会烂 / 什么量级。**到此为止即可**;其下六个子目录(`system`、`registry-data`、`submission-gates`、`readme-pipeline`、`site-surface`、`probes-and-decay`)是逐行机制档案,投稿者或复现构建时才需要。

### 第三站 · [`_leverage/`](../_leverage/README.md) — 影响面与杠杆(第二轴,四册独立)

**独立出册位于同级目录 [`_leverage/`](../_leverage/README.md)**,四册平级同源,各自有入口、规则源与独立校验器;`_digested/` 只留 `ecosystem/`、`mechanics/`、视图层与横切目录。**2026-12-19 四册已全部同步至 Sync 0009(`edb224dca`)与 DSH `0.3.0-rc.4`。**

`ecosystem/` 按「是什么」分类;`_leverage/` 按「**改了多大、多深、留了什么代价**」提问:

| 目录 | 标语 | 回答什么 |
|------|------|----------|
| [lever-prove-output](../_leverage/leverage/lever-prove-output/README.md) | 门禁装在哪一环,产物凭什么算完成 | 质量链六环;12 样本锁 40 位 `repo@commit` |
| [lever-draw-limit](../_leverage/leverage/lever-draw-limit/README.md) | 谁能碰什么,由谁强制,留下什么证据 | 信任三层;11 仓源码锁 40 位 `repo@commit`,覆盖 0.3.0 多可写根、路由准入与读围栏缺口 |
| [leverage-agent-collaboration](../_leverage/leverage-agent-collaboration/README.md)(第二册) | 协作跨到哪个边界,每跨一界多付什么 | 四家族 18 样本 + 横向协调卷 + 主动式代理参照;四道边界与其各自的税 |
| [leverage-reshape-product](../_leverage/leverage-reshape-product/README.md)(第三册) | 不改上游,DSH 能被组装成什么产品 | 产品栈七层;**通用插件** / **profile 级产品** / **自带宿主**三条路线分开算 |
| [leverage-lifecycle](../_leverage/leverage-lifecycle/README.md)(第四册) | 装一次,web 与 Desktop 两个面都能用 | 装 / 起 / 配 / 首启四阶段 + `SURFACES`/`REFERENCE`/`CHECKLIST`/`TRAPS`(含 E0–E31 隔离实测) |

**入口**:[`_leverage/README.md`](../_leverage/README.md) 是四册共同入口;各册均配 `BORROW.md`(按需求路由)与 `catalog.md`(全量清单)。**先过门再立卡,卡片数不随名单涨,不维护全库计数与命中率。**

## 横切目录

| 目录 | 用途 |
|------|------|
| [`_data/`](./_data/README.md) | **单一数据源(生成物)**:`cards.json` / `summary.json` / `health.md`,由卡片 frontmatter + live 快照汇总 |
| [`_coverage/`](./_coverage/00-index.md) | 覆盖矩阵:各专题与四册消化状态 + 研究工具自身的修复记录 |
| [`_change_log/`](./_change_log/00-index.md) | 上游同步记录:每次合入后哪些结论要复核(含取数通道对策) |
| [`_method/`](./_method/00-index.md) | **方法与纪律**:三层探针、数据从哪来、坑在哪(引用下载/星标/扩散数字前必读) |

## 分支纪律

| 分支 | 上面有什么 |
|------|------------|
| `main` | 干净的 upstream 镜像,不放研究材料 |
| `ethan` | 研究分支;非快进 merge `upstream/main` 同步 |

## 验证

```sh
node _digested/verify.mjs
node _digested/check-alignment.mjs
python3 _digested/ecosystem/cardmeta.py --check
python3 -m unittest discover -s _digested/ecosystem -p 'test_*.py'
```

- `verify.mjs` 校验 `_digested/` 与 `_faq_on_digested/` 两棵树:严格 UTF-8、LF 与单个结尾换行、相对链接与锚点(含同文件 `#锚点`),外加卡片 frontmatter / `★★★` commit / 八段 / 读者优先三节、SVG 证据级与链接、以及 `_data/{cards,summary}.json` 完整同步。
- `check-alignment.mjs` 守跨树对齐:同时检查 `_digested/`、`_faq_on_digested/`、`_leverage/` 与仓库真实条目总数(`16,390`)、四册刷新日期及禁用历史假结论残留。
- `cardmeta.py --check` 与 `unittest` 验证卡片 frontmatter 规则与 `census` / `delta` / `radar_probe` / `view_data` 回归测试。
- `_leverage/` 有自己独立的校验器(`node _leverage/verify.mjs`),两边互不依赖。二次研究见同级 [`_faq_on_digested/`](../_faq_on_digested/00-index.md)。
