# view_tools — 工具箱

> **状态**:已立册 · **10 张单卡(全部 ★★★)** · `tools` 类 **2,408 条**(占全表 `16,390` 条的 **14.7%**,第二大类;0009 新增 **+249** / 删除 **−17** / 改类 **+1**,占比 **−0.1pp**;owners **1,786**,单件 **86%**)· 另跨类纳入 `market` 元层锚 `dsh-market` · 数据截止 `edb224dca`(2026-12-19),实时快照 `2026-12-19`(见 [`_data/health.md`](../_data/health.md))。门槛与状态词定义见 [`../AGENTS.md`](../AGENTS.md) §三。

## 读者与价值

- **谁该读**:要把外部系统(SaaS API、数据库、搜索引擎、桌面 GUI、远程 MCP 服务)、原生代码仓工具链或插件分发/治理元层接进 DSH Agent 的技术选型者,以及设计工具适配层与权限边界的插件作者。
- **解决什么**:Agent 默认工具面有限,社区 2,408 条工具条目形态高度分散——有的仅 150 行配一个托管 MCP,有的自带 20 万行 Python 或 5 万行零 `unsafe` Rust 工作进程,高星往往属于母项目而非 DSH 插件本身。
- **适用面**:适合已有明确外部系统、高频代码仓/受限 Shell 需求或插件分发治理需求的个人和团队;不适合要求零外部依赖、无维护者或不能接受第三方云中转/默认遥测的高合规环境。
- **业务价值**:通过 10 张 ★★★ 源码卡把“主项目星标 vs 原生插件真实体量与下载、本地能力沙箱 vs 云中转、是否走 DSH 审批/沙箱链、是否真正暴露跨插件公共契约”逐一拆清;选型先看「适用面」「代价与边界」与月下载,再看星标。

![view_tools 插件图谱](plugin-map.svg)

> **状态优先**:本册 **10 张单卡**全部 ★★★ 源码级并补齐读者优先三节;其中 **`zhaoolee/notes#dsh-plugin` 标 `frozen`**(`dsh-plugin/` 自 `2026-08-15` 无提交、`peerDependencies` 停在 `^0.1.0-rc.6`),**`xiehuan123/dsh-deepread` 标 `stale`**(末次提交 `2026-09-11`,已停更 99 天),其余 **8 张**保持 `active`(详见 [`_data/health.md`](../_data/health.md))。`AiToEarn`/`treg`/`notes`/`argo` 的高星属主项目(`pre-dsh-host` 或整仓量纲),而新补入的 **`dsh-market`(15,092★,全库原生第 3、32 扩散候选)** 与 **`dsh-ops`(6,456★,`tools` 类原生第 1)** 是真正的原生高星重工程样本(两张新卡月下载待下轮 `live_probe.py` 补采);既有月下载头部为 `gating-hub` 21,968/mo、`argo-dsh` 7,031/mo、`computer-use` 4,591/mo。
> **怎么读图谱**:顶部置顶头部锚卡,下方按 3 个子分类展开全部 **10 张 ★★★ 卡**,标注边车(`⚠ 2026-08-19`)与实时(`2026-12-19`)星标、月下载与扩散数;抽样框为**目的性抽样**(锚 + 机制样本),不可外推为领域内比例。

## 卡表(10 张单卡,全部 ★★★)

| 子分类 | 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 一句话与形态 | 卡 |
|---|---|---:|---:|---|---|
| integration-bridge | `omdsh-dev/dsh-data-agent` | 145★ / 2,613/mo | 55★ / 1,746 | 9 种数据库 CLI 执行面 + 版本化 Schema Catalog | [01](integration-bridge/01-dsh-data-agent.md) ★★★ |
| integration-bridge | `yikart/AiToEarn#dsh-plugin-aitoearn` | 30,447★(主仓) / — | — | OAuth 2.1 全套自实现远程 MCP 桥 + 13 子技能包 | [02](integration-bridge/02-aitoearn.md) ★★★ |
| single-purpose | `superdesigndev/treg` | 11,110★(主仓) / — | 477★ / — | 150 行薄壳 + 4,197 个托管外部 API 接口 | [01](single-purpose/01-treg.md) ★★★ |
| single-purpose | `taxueseek/argo#dsh-plugin` | 295★(主仓) / 7,031/mo | 101★ / — | 20 万行 Python 搜索引擎的 4 千行 DSH 客户端 | [02](single-purpose/02-argo.md) ★★★ |
| single-purpose | `zhaoolee/notes#dsh-plugin` | 360★(主仓) / 779/mo | 147★ / — | 808 行 HTTP 客户端,默认出网由服务端渲染 PNG(`frozen`) | [03](single-purpose/03-notes.md) ★★★ |
| single-purpose | `Anionex/dsh-computer-use` | 120★ / 4,591/mo | 22★ / 360 | macOS Accessibility 快照 + `stateHash` 重校验 | [04](single-purpose/04-dsh-computer-use.md) ★★★ |
| single-purpose | `xiehuan123/dsh-deepread` | 75★ / 2,222/mo | 20★ / 1,974 | 五模式分段提炼精读流水线 + 预算 preflight(`stale`) | [05](single-purpose/05-dsh-deepread.md) ★★★ |
| single-purpose | `T-Auto/dsh-ops` | 6,456★ / — | — | 跨平台 10-crate Rust 能力沙箱文件工具链 + Windows 受限 Bash IPC(`tools` 原生第 1) | [06](single-purpose/06-dsh-ops.md) ★★★ |
| toolchain-meta | `Noob-stupid/dsh-plugin-gating-hub` | 139★ / 21,968/mo | 54★ / — | 文件层升级门控(预检/备份回滚/隔离);无 `ctx.provide` | [01](toolchain-meta/01-gating-hub.md) ★★★ |
| toolchain-meta | `dsh-market/dsh-market` | 15,092★ / — | 1,100★ / — | 可视化市场 + 独立救生页 + `ctx.provide('market')` / Update API v1;0009 扩散 32 候选(注册表 `market` 类) | [02](toolchain-meta/02-dsh-market.md) ★★★ |

> **未立卡待孵成员**:百度官方 org `baidu/aiqicha-dsh-mcp-oauth`(+ legal/tender 变体,OAuth 远程 MCP 桥,见 [integration-bridge/README.md](integration-bridge/README.md));以及 0009 雷达新冒头工具 `beacon-ai-labs/dsh-explore`(66★)、`wzmstudio/dsh-comsol`(29★)、`ZjzMisaka/dsh-meeting`(17★)、`yangxu52/dsh-niu-shell`(13★)。

## 快照与子分类

本期(Sync 0009,`9dd2d8e54 → edb224dca`)`tools` 达 **2,408 条**(占比 **14.7%**,稳居全表第二大类),较上期 `2,175` 净增 **+233**(新增 **+249** / 删除 **−17** / 改类 **+1**,占比漂移 **−0.1pp**);独立 owners **1,786**,单件作者占比 **86%**——头部大类里作者多样性最好。

| 子分类 | 定义 | 已立卡 | 成员数(已确认) |
|--------|------|-------:|----------------|
| [single-purpose](single-purpose/README.md) | 单点工具:完成一件明确业务能力或本地执行面的专职工具 | 6 (全 ★★★) | 6 例 |
| [integration-bridge](integration-bridge/README.md) | 集成桥:把外部服务、协议或数据源接进 DSH | 2 (全 ★★★) | 2 例 + 1 组待孵候选 |
| [toolchain-meta](toolchain-meta/README.md) | 工具链元层:不完成业务但承担分发/门控/注册/公共更新协议 | 2 (全 ★★★) | 2 例(含跨类 `market` 锚) |

## 本期动向(Sync 0009)

本期新增 **249 条**(全表第二);结合 0009 实时雷达(`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`),仍是“杂类收纳 + 垂直外部系统接入”格局,但原生重工程头部已非常清晰:

- **原生系统级工具链与分发元层立卡补齐**:本轮将 `tools` 类原生第 1 的 `T-Auto/dsh-ops`(6,456★,Rust `cap-std` 工作进程 + Windows 受限 Bash IPC)与跨类工具链元层核心锚 `dsh-market/dsh-market`(15,092★,32 扩散候选,已发布 `ctx.provide('market')` 与 `/dsh-market/api/v1/*`)正式纳入 ★★★ 源码卡,填补了此前“只有主仓高星、缺原生重锚”的视野空白。
- **浏览器自动化与 MCP 桥(新增约 39 条含 browser/CDP/playwright,34 条含 MCP)**:持续往既有接缝灌入垂直桥接,如 `wzmstudio/dsh-comsol`(29★,Windows COMSOL Multiphysics 6.1 MCP + 侧栏)把专业工业仿真软件搬进对话流。
- **互动展示与原生运行环境补齐**:`beacon-ai-labs/dsh-explore`(66★,本期 `tools` 雷达最高,互动 AI 项目画廊与侧栏试玩)、`ZjzMisaka/dsh-meeting`(17★,实时字幕多语会议纪要)、`yangxu52/dsh-niu-shell`(13★,内置 Niubash 的 Windows 免 WSL 原生 Bash 工具)分别补齐展示、办公采集与 Windows 底层命令执行痛点。
- **文档与办公流持续增长(新增约 18 条含 pdf/docx/xlsx/pptx/office/markdown)**:仍是 `tools` 内高频长尾,但暂未跑出被第三方广泛依赖的标准原语。

## 稳定性判读

供给持续稳定、owner 分布最散(86% 单件);**10 张 ★★★ 单卡读完后,工具箱的头部格局从“纯主仓高星分散”演进为“元层双契约锚成型 + 原生重工程工具链崛起 + 其余八种垂直形态并行”**:

- **主仓高星 ≠ 插件生态标准**:`AiToEarn`(30,447★)与 `treg`(11,110★)的万星量纲都属于上游主项目,DSH 插件层分别是 1,433 行 OAuth MCP 桥与 150 行配置薄壳;`argo`(295★)与 `notes`(360★)的星标同样归属主仓。
- **原生重工程样本与真正元层锚已现身**:`dsh-market`(15,092★,79k 行源码 + 93k 行测试)通过 `ctx.provide('market')` 与 `/dsh-market/api/v1/*` 占据分发/更新元层生态位(0009 扩散 32 候选);`dsh-ops`(6,456★,37k 行 TS + 51k 行 Rust/C++ + 62k 行测试)以能力沙箱 + 凭据围栏 + Windows 受限 Bash IPC 成为 `tools` 类首个原生高星系统工程样本,并与 `dsh-win-pwsh7` 形成双向伴侣联动。
- **中腰部原生插件看下载与机制密度**:`gating-hub`(21,968 月下载)、`argo-dsh`(7,031 月下载)、`computer-use`(4,591 月下载,182 测试)、`dsh-data-agent`(2,613 月下载)、`deepread`(2,222 月下载)代表了真实的插件侧装机流,但各自聚焦独立场景、第三方扩散均为 **0**。

判断:`tools` 主体仍保持“杂类收纳 + 垂直接入”的分散格局,但**分发/更新元层(`dsh-market`)与底层文件/Shell 执行面(`dsh-ops`)已经跑出高工程密度的原生头部**;后续重点跟踪这两条线的真实 npm 月下载、跨 DSH 0.3 稳定度及第三方协议采纳度。
