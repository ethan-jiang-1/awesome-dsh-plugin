---
title: "BACKLOG · 分诊结果与缺口候选"
domain: agent-collab
kind: index
positioning: "18 张样本的机制族分诊（14 典型 + 4 变体）、Sync 0009 主动式/治理分诊、兼容状态与十问缺口。"
read_when: "要补样本、想知道某张卡为什么是变体/退役，或某个问题为什么还没有卡。"
status: living
updated: 2026-12-19
budget: 145
---
# BACKLOG · 分诊与缺口

> **规则**：候选先过 [`00-map` §7](../00-map.md#7-三道门先过门再立卡) 三道门；不过就留一行，**不立卡、不占卡位、不进 catalog**。
> 本表是分级与去重的**决定记录**；卡片上的 `tier` 由 B4 批次统一写入。

## 0. 分诊口径

- **机制族**：一个「状态归属 + 控制流」的组合。同族只留一个典型。
- **分级**：典型 / 变体 / 反例（[`00-map` §9](../00-map.md#9-样本分级与强制去重)）。
- **生命状态**：`active` / `retired` / `unpublished` / `blocked`（与分级正交，进 `reference/COMPAT.md`）。

## 1. 分诊表（18/18）

| # | 样本 | 机制族 | 分级 | 生命状态 | 理由 |
|---|---|---|---|---|---|
| 01 | `NanmiCoder/dsh-agent-teams` | T1 有状态团队运行时 | **典型** | active | captain + 可续子代理 + 磁盘 team.json + idle 边沿调度 + Web 503 门（`0.1.30`，适配至 `0.2.2-rc.2`） |
| 02 | `toolclub/dsh-agent-team-gui` | T1 | 变体 | blocked | 与 01 同族；差异在 pre-step 派工与 on-demand；npm 404 且 21 peer 钉 `>=0.1.5-rc.1 <0.1.6-0`、`toolFilter/persona` 已换 `agentPreset` |
| 05 | `Mlte0907/dsh-teams-x` | T1 | 变体 | blocked | 与 01 同骨架；差异在质量门自动返工 + 跨进程文件锁。0.11.5 从未发布 |
| 12 | `2507483326/dsh-eteams` | T1 | 变体 | blocked | 与 01 同族；差异在 SQLite + persona 走请求参数。该参数仅 0.1.x 成立 |
| 04 | `limuyang2/agent-team` | T2 独立根 Agent 团队 | **典型** | blocked | 成员是独立根 Agent（禁 parentSession），与 T1 是成员模型的分水岭；peer 钉 `^0.1.1-rc.2` 不含 `0.2.x`/`0.3.0-rc.4` |
| 10 | `Asher-2000/dsh-expert-mode` | T3 无插件路线 | **典型** | blocked | 全册唯一「不写插件、用 composition 写协作」；0.2.x/0.3.0-rc.4 五处硬伤，正好当兼容性教材 |
| 16 | `tkaiz0406/dsh-subagent-route-pin` | D1 子代理模型路由 | **典型** | active | 0.2.x 上真正生效的是 `startActivation` 钩子（`0.3.0-rc.4` 改 `continuable: true` 后需复核包装器） |
| 15 | `Garybot126/dsh-subagent-models` | D1 | 变体 | active | 与 16 同族；差异在 `agent/request` 覆写而非 provider 包装 |
| 17 | `aleskxyz/dsh-subagent-fork-lite` | D2 子代理上下文窗口 | **典型** | blocked | 唯一「截断 fork seed」样本；面向 0.1.x，peer/capabilities 不含 `0.2.x`/`0.3.0-rc.4`，且在 `edb224dca` 已 `off-registry` |
| 03 | `omdsh-dev/dsh_workflow` | P1 可重放编排 | **典型** | unpublished | 不可变胶囊 + 内容键缓存，唯一可重放机制；`0.2.x`/`0.3.0-rc.4` 只读路径因缺 `toolFilter` fail-closed |
| 11 | `february2015/dsh-taskswarm` | P2 文件隔离 | **典型** | retired | 每 lane 一个 worktree；npm 已全量下架，只能源码参考 |
| 09 | `IKEASven69/dsh-takeover` | C1 会话接力 | **典型** | unpublished | 文件总线 + `open(claim,'wx')` 恰好一次；替换的是会话不是进程 |
| 08 | `Chinesezjc/dsh-interconnect` | C2a 直连实例消息 | **典型** | active | 每对端一条持久 WS + `self` 回环 + HMAC-SHA256 配对（`0.17.0`，npm 停 `0.15.0`）；仍无幂等、无离线队列 |
| 13 | `Noelune/dsh-agent-relay` | C2b broker | **典型** | unpublished | 与 08 的直连 WS 不是同一机制：HTTP broker + 租约投递 + 幂等键 + wake；0.6–0.8 未发布，0.5.0 没有这些机制 |
| 06 | `zbzbhs/dsh-remote-agent` | C3 远端执行 | **典型** | active | 副机跑完整 loop；凭证不过协议但 hub 可 exec，信任边界代表 |
| 14 | `PerryLink/dsh-team-rooms` | C4 跨会话持久化 | **典型** | retired | 房间存储为权威 + 单写链；仓库 archived，且 `0.2.x`/`0.3.0-rc.4` 禁写 `team-room/fact` |
| 07 | `Nwflower/dsh-file-claim` | X1 写冲突拦截 | **典型** | active | 唯一在写路径上返回 deny 的样本；无 epoch 是它的已知洞 |
| 18 | `GM-HZ/agent-dag-workflow` | P3 声明式 DAG | **典型** | active | 唯一把「模板 + 断点 + 三档重放 + 宿主限额」做全的样本；npm/tag/commit/CI 四层对齐 |

**结论**：14 族 / 14 典型 / 4 变体；9 张有明确兼容/可用性阻断（02/04/05/10/11/12/13/14/17，其中 17 已 `off-registry`，另 03 只读路径在 `0.2.x`/`0.3.0-rc.4` fail-closed）。**08 直连与 13 broker 拆族**（C2a/C2b）——机制不同，不是近重复。

## 2. B4 要执行的降级动作

1. 4 张变体卡（02/05/12/15）在卡首加「定位（变体）」差异段；正文深度保留，机制细节仍以 memo 为准。
2. 18 张卡页头补 `tier` / `life` / `evidence` / `answers` 四个字段。
3. `encyclopedia` 主表分两段：14 典型在前，4 变体在后；计数不手写。
4. `00-map` §3 的样本坐标改为按族列，不再按编号列。
5. 任一降级都要在 `catalog` 保留行（去重不删档）。

## 3. 十问缺口的候选方向

不点名未核实的仓库；按判据去搜、去分诊。

| 缺口 | 要找什么 | 判据（过了才立卡） | 上限 |
|---|---|---|---|
| ~~Q4 声明式 DAG / 重放~~ | 已立卡：样本 18 | 模板在 spec 里、恢复与重放分开、额度可核 | 已完成 |
| Q6 fencing / 租约 | 写路径上带 epoch 或 CAS 的协调插件 | 能指出拒绝发生在哪一行；有失锁路径 | **`edb224dca` 仍无合格样本**（`0.3.0-rc.4` `withFileLock` 仅单机文件互斥且无 `fsync`；`dsh-agent-team` 与 `DSH-taskboard` CAS 仅护任务元数据） |
| Q5 离线队列 | 断链后可补投的消息通道 | 队列持久化位置可指认；幂等键存在 | **`edb224dca` 仍无已发布合格样本**（`dsh-schedule.submit` 忙即拒不排队，`08@0.17.0` 仍无队列/幂等，13 未发 npm） |
| Q1/Q8/Q9 | **不靠新样本**：章节 + 文献 `[LIT]` + 试验台 R 记录 | 能给出判据与默认选择 | 0 张 |

**若 Q4/Q6 都搜不到合格样本**：不硬凑，改用「宿主已有能力 + 反例」写判据，并在本表记原因。

## 2.1 B3 分诊记录（2026-11-01）

召回口径：`data/plugins/*.yml` 按 `dag / graph / 拓扑 / 依赖图 / epoch / 租约 / 幂等 / offline` 粗筛；只对通过初筛的 6 个读 README/package。

| 候选 | 命中缺口 | 判定 | 理由 |
|---|---|---|---|
| `GM-HZ/agent-dag-workflow` | Q4 | **立卡（18）** | 模板/引擎/重放/限额四段齐全；npm↔tag↔commit↔CI 对齐 |
| `hoyyang/dsh-plan-board` | Q4 | 不立卡 | 规划看板 + 人审门，没有执行引擎；答案在「规划」不在「编排」 |
| `LeemanCheung/dsh-task-dag` | Q4 | 不立卡 | 只做投影/可视化，不调度 |
| `hunmer/dsh-team-control` | Q4/团队 | 暂缓 | 有 DAG 自动派发与四域权限，但属 teams 同族；先解决「同族只留一个典型」再议 |
| `zzd1990/dsh-parallel-dev` | Q4 | 不立卡 | 是验收门/看板，不是编排模型 |
| `nicecx/dsh-task-queue` | Q6 | 不立卡 | 租约 + 并发 1 是「避免并发」，不是 fencing；无 epoch token |

**Q5/Q6 的结论（2026-12-19 @ `edb224dca` 复核）**：`0.3.0-rc.4` 的 `dsh-atomic-write` `withFileLock` 解决了单机文件读改写丢更新（R4a/R4b），但无 `fsync`、非工具写路径 epoch/fencing；`dsh-schedule.submit` 忙即拒 `SOURCE_TASK_BUSY` 不排队，`08@0.17.0` 的联邦 Draft 0.1 仍未实现。Q5/Q6 继续保持「中」，不硬凑样本。

## 2.2 Sync 0009 主动式代理与治理型协作分诊（2026-12-19 @ `edb224dca`，16,390 条）

| 候选 / 生态线 | 命中问题 | 判定 | 理由 |
|---|---|---|---|
| **Proactive Agent / Superagent**（[`_digested/view_proactive_agent`](../../../_digested/view_proactive_agent/README.md)） | 外部触发 vs 聊天派生 | **入参照系（不重复立卡）** | 独立定义事件驱动外部源 + `SourceKind` 契约 + Policy/Mandate + Ticket；`_digested` 已有 6 张源码卡，本册在 `00-map`/`encyclopedia`/`SEAMS`/`coordination` 显式对照 |
| `shengsheng90/DSH-taskboard` | Q3 任务板与人验收权 | **入参照系（暂不另立卡）** | 已有 `_digested` ★★★ 源码卡（SQLite 唯一索引 + `requireHuman` 锁验收权 + `dsh-goal` 认领）；反例价值在缺 `PRAGMA busy_timeout` 跨进程 0 ms 报错与 18 种 workflow 节点零执行器 |
| `orziz/odai`（`odai-dsh-plugin`） | Q1/Q3/Q9 治理与职责路由 | **入参照系（暂不另立卡）** | 已有 `_digested` ★★★ 源码卡（独立 `fsync` JSONL 证据账本 + SHA-256 不可变快照 + 角色权限/模型解耦）；反例价值在精确 peer `0.2.2-rc.1` 退化与监听器强耦合 |
| `Jon-Gaara/dsh-agent-orchestrator` | Q2/Q3 Router/Worker 分裂 + Q5 报告重试 | **高优候选（待 L1 源码复核）** | 注册表自述结构性工具分裂（Router 零执行工具 / Worker 屏蔽路由工具）+ 面板代审被卡 Worker + Watchdog + 报告投递重试；待抽源码核对后决定是否新立一族 |
| `BioAIEvolu/dsh-superagent-ptc` | Q3/Q4 Preset-first 长任务监督 | **候选（待 L1 源码复核）** | 注册表自述以 preset 叠加原生 PTC/Agent/Goal/Teams、不另造 loop/任务板，带 Mandate 与 `SnapshotProof`；需源码核对是否真无独立状态机 |

## 4. 不立卡的理由（已排除）

- **同族第二、第三个团队 runtime**（02/05/12）：机制谱不变，降为变体。
- **同机制第二张路由卡**（15）：差异只在挂载点，降为变体。
- **独立 broker 族（13）的发布物限定**：13 已按 §1 拆为独立机制族 `C2b broker` 的**典型**（不是 08 的变体），但因 0.6–0.8 未发布（npm 停在 0.5.0），其生命状态标为 `unpublished`——引用时必须指明走源码而非 npm 发布物。
- **任何 ★ 高但机制与已有典型重复的候选**：读 README 即可排除，不进 L3。

## 5. 复核触发条件与已触发处置

| 触发 | 状态（2026-12-19） | 动作 |
|---|---|---|
| 上游 `dsh-experimental-agent-team` 毕业或改限制 | **已触发并处置** | `0.3.0-rc.4` 已毕业为 `@deepseek-ai/dsh-agent-team`（+ `dsh-tool-agent-team` / `dsh-client-ui-agent-team`，合流 `dsh-tool-subagent-control`），弃历史 roster/mailbox 投影，保 `expectedRevision` CAS 与建议性 `writeScopes`；已同步 `00-map`/`SEAMS`/`teams`/`coordination`/`TRAPS` |
| DSH 基线从 `0.2.1-rc.3` 升级 | **已触发并处置** | 已升至 **`0.3.0-rc.4`**（388 包，新增 `withFileLock`、`dsh-goal`、`dsh-schedule`，`dsh-subagent` 改 `continuable: true`）；`COMPAT` 已全表复核 |
| 某 `retired` 样本复活 | 待观察 | 生命状态改 `active`，证据等级重评 |
| B2 实测推翻某张卡的机制 | 持续有效 | 该卡 `tier` 改 `反例`，`TRAPS` 记「曾经这么以为」 |
| 连续 3 个候选都只是变体 | 持续有效 | 本批停止扩样本（饱和判据） |
