# `_view/` 工作规则

四块板是**对外第一屏**:读者只读这里就要能回答 ①什么冒出来了 ②哪里热闹 ③热闹领域里谁说了算 ④**哪些干货可直接借鉴**。通用纪律(底线、覆盖式重建、⚠ 标注)在 [`../AGENTS.md`](../AGENTS.md),这里只写本目录的页面契约。

## 页面契约

| 页 | 回答 | 必须有的字段 |
|----|------|--------------|
| `README.md` | 入口:四块板索引 + 领域册表(标明类目大册/跨域专题)+ 册内结构 | 数据截止、复现命令、⚠ 数据边界 |
| `01-emerging.md` | 新 owner 榜(本期首见、≥2 条)、雷达新苗子榜、标签增长 Top | 区间、净增、雷达采样日与覆盖率、复现命令 |
| `02-heat-map.md` | 23 类热度表(新增/删除/占比漂移/单件占比) | 真/假热闹的判据说明 |
| `03-anchors.md` | 锚的两轴表 + 全类目锚清单(含新增头部与实时快照对照) | 声量、扩散候选分层 + 卡内采纳数、单卡链接 |
| `04-leverage.md` | 干货与借鉴总索引(收口 `view_*` 源码卡与 `_leverage/` 四册精华) | 按问题路由表、模式库(含代价/出处)、反模式表、四册直链 |

每页顶部必须有:**本期区间**(old→new 短 hash,04 板可写基线与更新时间)、**数据截止**、**复现命令**。

## 重建步骤

1. `python3 ../ecosystem/census.py` — 全量分布与标签。
2. `python3 ../ecosystem/delta.py <old-ref> <new-ref>` — 两期差异:新增/删除、类目热度、锚候选、模仿信号(③b 候选分层)、标签增长(①b)。
3. `python3 ../ecosystem/live_probe.py --asof YYYY-MM-DD` + `python3 ../ecosystem/radar_probe.py --delta <old-ref> <new-ref> --asof YYYY-MM-DD` — 刷全量领域册单卡(现 9 册 74 卡)实时快照与本期新增雷达。
4. `python3 ../ecosystem/view_data.py` + `python3 ./svggen.py` — 把卡片 frontmatter + 最新 live 快照汇成 `_data/` 并同步再生各领域册 `plugin-map.svg`;领域册锚表/健康表从 `_data/` 取数。
5. 按上表**整页重写** `01/02/03`;`04-leverage.md` 仅在新增重要机制卡或 `_leverage/` 更新时增量刷新;`README.md` 只在立册或规则变化时改。
6. 领域册的快照数字同步刷新(见各册 `AGENTS.md`)。

## 本板特有

- **锚不是星标榜**:`03-anchors.md` 先按扩散(第三方提及)排,再给星标视图——这是本板最容易写错的地方。
- 新增领域册时,在本目录 `README.md` 的册表加一行,并给该册建 `AGENTS.md`;子分类只建 `README.md`。
