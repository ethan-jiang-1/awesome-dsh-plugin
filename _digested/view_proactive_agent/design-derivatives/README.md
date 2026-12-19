# design-derivatives — 只借领域模型,另写实现

> D3 层:仓库里没有上游代码、没有 `stateDir`/`orchestrator.sqlite`/Source 契约,但在文档、结构或提示词层面明确以 `dsh-superagent` 的领域模型为起点。**本子分类 6 个成员,已立 1 张卡(01-mycf711);NattoCB、imperial、ptc、fleet、agent-orchestrator 留待观察。** 实时星标与下载为 2026-12-19 实测。

## 定义

同时满足:

1. 自述或代码注释点名上游设计(不是只叫 superagent);
2. 保留上游至少两个核心概念(如 Router/Worker、Ticket/Mandate、人只在拍板时出现);
3. 反证:无同名包/id、无 vendored 目录、不读上游数据、不注册 `ctx.orchestrator` Source 或 `bridge.js`。

**为什么单列**:设计衍生能说明"这套语义能不能脱离原实现成立",但它们对上游没有依赖边——不能算进"11 个真依赖"。

## 成员

| 条目 | 实时声量(12-19) | 保留了什么 | 丢了什么 | 卡 / 深读 |
|------|----------------:|------------|----------|-----------|
| `MYCF711/dsh-session-superagent` | **60★** / npm **36,514/月** | 会话级唤醒 + 单 Ticket 的"守";`worker` 模式才建独立 Session | Ticket 作为可移交主体、Mandate 版本、Subscription 扇出、结构化 Report 四态 | [01-mycf711](01-mycf711.md) · [FAQ](../../../_faq_on_digested/02_superagent-dependents/lines/10-session-level.md) |
| `geyonder/dsh-superagent-fleet#package` | **5★** | 0008 新增(`@c661e71b`, `0.12.0`):受官方 Super Agent 启发的多项目总控台,集中呈现待拍板会话 + 一句话语义路由 + `.memory/` | 上游 `Source`/外部事件准入/`orchestrator.sqlite` 与工单台账;完全独立实现 | 未单开页(待观察) |
| `BioAIEvolu/dsh-superagent-ptc` | **4★** | 0008 新增(`@ddd44f4c`, `0.1.12-dev.1`):版本化目标锚点、Mandate 有界委派、独立 Reviewer 验收、证据门与 SnapshotProof 恢复 | 外部 Source 与独立路由器;以 preset 叠加在原生 PTC/Agent/Goal/Teams 之上 | 未单开页(待观察) |
| `shilaoban666/dsh-imperial-court` | 2★(11-26) | Router–Worker、人只在拍板时出现、隔离 worktree/分支 | 上游的 Source/Channel;执行体是自己的多 CLI + 三省六部审查 | 未单开页(独立产品) |
| `NattoCB/dsh-plugin-superagent` | 0★(11-26) | 持久工单 + 可替换 DSH 会话 + 项目矩阵 | 上游的 Eval/Policy/Mandate;工单状态部分跟随会话 | 未单开页(低影响) |
| `Jon-Gaara/dsh-agent-orchestrator` | **0★** | 0009 新增(注册表自述待源码复核):Router/Worker 结构性工具隔离(Router 无执行工具、Worker 屏蔽路由工具)+ 独立 Worker 面板审批与 Watchdog | 无外部 Source 准入与上游存储契约(按自述为独立编排插件) | 未单开页(0009 新增) |

## 读法

- **保留/丢弃表比功能列表有用**:D3 的价值在"哪条语义被证明可省"。`MYCF711` 的 `official-decomp` 明写 v0.9"不复制完整 Ticket 状态机",v2.0 又补回五个房间——这是被文档记录下来的设计漂移;`BioAIEvolu/dsh-superagent-ptc` 则只借 `Mandate` + 独立验收概念叠加在原生 PTC/Teams 上,证明编排不一定要另造外置 loop。
- **确认点在哪**:`imperial` 把"批红"做成唯一合并闸;`MYCF711` 把确认前移到"装守"和 "ack";`fleet` 聚焦跨仓库待拍板视图;`ptc` 走独立 Reviewer + 证据门;`agent-orchestrator` 把卡在工具审批的 Worker 审批拉到总控面板。
- **不拿星标当依赖证据**:60★ / 月下载 36,514 的 `MYCF711` 也不在同批任何一条依赖边上。

## 立卡条件

默认 ≥500★;本层最高 60★,不达标。已按机制例外立 **[01-mycf711](01-mycf711.md)**:唯一有社区量纲且月下载 3.6 万+ 的 D3,"降级取舍"写得最清楚。其余 5 个暂不立卡——`ptc`、`fleet`、`agent-orchestrator` 为 0008/0009 新进样本(0–5★),留待后续观察声量与协议复用情况。
