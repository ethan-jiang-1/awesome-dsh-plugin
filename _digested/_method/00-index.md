# `_method` · 方法与纪律

> 横切目录(同 [`_change_log/`](../_change_log/00-index.md)、[`_coverage/`](../_coverage/00-index.md) 级别):收录**跨专题的方法论**——怎么拿到可信数据、怎么保证结论不烂。它们不描述 DSH 是什么,描述"我们的结论是怎么来的、何时会失效"。

## 为什么这个目录重要

`_digested/` 的所有数字都建立在**数据源选择**之上,而数据源本身会骗人:

- 仓库边车是冻结快照(0001 实测:15 天 3213 commits,下载榜数字纹丝不动;0009 核对:`downloads.json` 624 行中 **623 行停在 `2026-08-19`、1 行 `2026-08-25`**,`stars.json` 1440 行中 **1438 行 `2026-08-19`、1 行 `2026-09-04`、1 行 `2026-11-02`**);
- 上游 catalog 的 npm 发布会停(09-08 后曾停更),且 0009 上游合并 `npmmirror` 后引入镜像/扫描 bot 下载噪声;
- 公开 API 有网络可达性、限流、包名撞名三层坑,每层都能让结论**静默**出错(不是报错,是给你一个看似合理的错数字);
- 研究脚本自身的解析器或截断逻辑也会静默制造假结论(例如 0006–0008 的 "5% 缺中文" 与 0008 新 owner ≥2 误报 25 个,均在 0009 查出并根治)。

这些对策不沉淀下来,下次同步就是重新踩一遍;更危险的是不知道要踩,直接引用了被污染的数字。所以方法档案与数据文档同级、且优先级更高。

## 目录

| 文件 | 内容 | 什么时候必读 |
|------|------|--------------|
| [01-fresh-probe](01-fresh-probe.md) | 全量自采历史管线:七个坑与对策、0009 脚本修复、全部历史与三层快照总目 | 引用历史全量下载数字(2026-09-12)或维护 [`fresh_probe.py`](../ecosystem/fresh_probe.py) 之前 |
| [02-anchor-metrics](02-anchor-metrics.md) | **三层实时探针(`live_probe` / `radar_probe`)**与锚的两轴:提及/同名/采纳三层口径、`delta.py` ③b、frontmatter `npm:` 覆写与 `--asof` 倒填护栏、`live/radar/stars-2026-12-19.json` 时效表 | 引用扩散数、全库星标、卡片实时星标/下载之前;跑或改 `delta.py` / `live_probe.py` / `radar_probe.py` 之前 |

## 数据源层级(30 秒版)

| 层 | 可信度与时效 | 用途 |
|----|--------------|------|
| 仓库提交边车 `data/*.json` | **冻结地板**(`downloads.json` 623×`08-19` + 1×`08-25`,join 594/16390;`stars.json` 1438×`08-19` + 1×`09-04` + 1×`11-02`,join 1403/16390;`capabilities.json` `2026-09-24`,join 3728/16390) | 历史锚点与覆盖率分母参照,不可用于趋势 |
| npm `dsh-plugin-catalog` 包 | 夜间发布(可能停更;0009 起含 `npmmirror` 合并下载) | 备用基线(早期转储见 `_snapshots/catalog-*.json`) |
| 历史全量自采 `fresh_probe.py` | **2026-09-12 完整快照**(3552 名单口径);名单扩至 16k 后受 GitHub REST 5,000/hr 瓶颈不再常态全跑 | 全量 npm 归因/转化率的历史参照基线 |
| **三层实时探针(`live_probe.py` + `radar_probe.py`)** | **2026-12-19 最新截面**(Tier 1 `live` 136/137 仓 + 57/71 包;Tier 2 全库 GraphQL `stars` 15652/15788 = 99.1%;Tier 2+3 增量 `radar-0008`/`radar-0009`) | **当前日常主数据源**:卡片健康度、全库星标分布、每期过线新苗子与单源 `api.npmjs.org` 月下载 |

## 研究工具自身的修复史

自研脚本的历次修复都瞄准**"会静默出错"**的地方,而不是明显崩溃的地方:

### 0002 修复(早期基线)
- [`census.py`](../ecosystem/census.py):(a) 行内 `#` 注释剥离(防 PR 模板注释粘进 `category:` 造出幽灵类目);(b) 新增 ⑧ 节将「新队列 vs 存量」类目漂移口径落盘。
- [`fresh_probe.py`](../ecosystem/fresh_probe.py):长尾回源四个连环坑(`RemoteDisconnected`/`IncompleteRead`、未知写进缓存固化成未发布、整轮末才落盘、DNS 卡死无调用级硬期限),见 [01 §3 坑 7](01-fresh-probe.md)。

### 0005–0006 修复(YAML 容错)
- `census.py`:补 JSON-in-`.yml` 回退(0005)、多行引号折叠与整文件统一缩进(0006)。

### 0009 修复(2026-12-19 全面对齐轮)
- [`census.py`](../ecosystem/census.py) + [`test_census.py`](../ecosystem/test_census.py):修复普通未加引号英文描述里的撇号(`user's` / `don't`)误触发多行引号状态、静默吞掉下一行 `zh:`/`icon:` 的解析 bug(终结 0006–0008 连续三轮 "5% 缺中文" 误报,实测中英文均 **100.0%**);新增 YAML 块标量(`>`/`|`)解析与 `HTTP_NO_CHECK_RE` 无鉴权披露统计;配 6 例单元测试。
- [`delta.py`](../ecosystem/delta.py) + [`test_delta.py`](../ecosystem/test_delta.py):修复 `emerging_new_owners()` 先 `most_common(40)` 截断再滤老作者导致的漏算 bug(同步勘误 0008 的 25→126);新增原地改类 `recat` 统计、锚词扩至 22 项(`TOKEN_PATTERNS` 统一正则,含 `dsh-im(?![a-z])` 防 `dsh-image` 误报)及 ③b 跨期 `(Δ)` 增减;临时解包改 `TemporaryDirectory` 自动清理。
- [`live_probe.py`](../ecosystem/live_probe.py) + [`radar_probe.py`](../ecosystem/radar_probe.py):支持卡片 frontmatter 显式 `npm:` 覆写(`none` 表示多子包不绑单包)、monorepo `#sub`/`/tree/...` 子路径回源、跳过 `private: true` 根包、npm registry 归属核验(防 `openbot`/`nod` 撞名污染),以及 `--asof` 倒填护栏(默认禁止 `--asof` 早于当前 UTC 日期,需 `--allow-backdate` 显式放行)。
- [`fresh_probe.py`](../ecosystem/fresh_probe.py):补 `raw_npm_name()` 的 `http.client.HTTPException` 捕获;修 `validate_names()` 内 `good = False` 未按 URL 重置的串染与超时预算立即 `break` 兜底(`VALIDATE_WORKERS` 10→6);修 `fetch_downloads()` 同包多条目覆盖并把未知下载改为 `None` 绝不伪造 `0`;修 `fetch_stars()` 仓库名正则校验。
- [`cardmeta.py`](../ecosystem/cardmeta.py) / [`view_data.py`](../ecosystem/view_data.py) / [`svggen.py`](../_view/svggen.py) / [`verify.mjs`](../verify.mjs) / [`check-alignment.mjs`](../check-alignment.mjs):`cardmeta.py --check` 与 `verify.mjs` 规则完全对齐;`view_data.py` 接入 `resolve_card_npm()` 与 `future-pushed-at` 告警;`svggen.py` 补全 `LANE_ZH`、边车大小写无关匹配与 `0★` 实时值保护;`verify.mjs` 增同文件 `#锚点` 与 `_data/` 同步校验;新增 `check-alignment.mjs` 跨树对齐门禁。

## 预留位

- census.py 的 34 组标签正则口径与已知误报史(暂记于 [ecosystem/02](../ecosystem/02-tech-landscape.md) 方法注记);
- 机制专题"逐行核验"的复核流程(暂记于 [`_coverage/`](../_coverage/00-index.md));
- 上游同步的取数通道对策(见 [`_change_log/00-index`](../_change_log/00-index.md));
- `data/capabilities.json` 的静态扫描边界与"提交地板无回写、线上 `/p/` 审计卡吃运行态"双面差异(见 [probes-and-decay/00](../mechanics/probes-and-decay/00-map.md) 与 [site-surface/00](../mechanics/site-surface/00-map.md))。
