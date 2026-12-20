---
title: "团队：roster 存在哪、任务板怎么裁、消息怎么投"
domain: agent-teams
kind: index
positioning: "家族篇：原生 Team 的会话日志权威/CAS/writeScopes 真相、六个样本的偏离、三条判据与失效。"
read_when: "要建多 agent 团队，或判断一个团队插件的状态与冲突模型。"
status: living
updated: 2026-12-19
budget: 130
---
# 团队：多成员如何编队、调度、共享任务板

> 本家族篇固定四段：**原生怎么做 → 样本怎么偏离 → 三条判据 → 失效与开放问题**。样本细节在卡，证据在 memo。

![原生 Team 状态归属与六样本偏离对照](./figures/team-state-and-conflict.svg)

## 1. 原生怎么做（`@deepseek-ai/dsh@0.3.0-rc.4`）

**`@deepseek-ai/dsh-experimental-agent-team` 已毕业为 `@deepseek-ai/dsh-agent-team`**（配 `dsh-tool-agent-team`、`dsh-client-ui-agent-team`，随 `dsh-base` / `dsh-web-app` 默认加载，新会话默认 `defaultEnabled: false`，在模型菜单开关并持久化 `team/mode`）。权威状态仍在 Lead 的会话日志里，但**不再维护独立 roster 与邮箱投影**：投影直接忽略历史 `team/member`、`team/message/queued`、`team/message/delivered` 记录且不保留负载，只存任务板、模式与恢复元数据 `[SRC-DSH]` `dsh-agent-team/README.md:28-30,142,150`。成员发现、按名通信、等待与中断全部合流到 `dsh-subagent` + `dsh-tool-subagent-control`（`send_message` / `list_agents` / `wait_agent` / `interrupt_agent`，内置配置 `interrupt: false`，`dsh-base/cordis.patch.yml:407-410`）。

**任务板是乐观并发，不是锁**：每次变更带 `expectedRevision`，不匹配抛 `TEAM_TASK_STALE_REVISION` `[SRC-DSH]` `dsh-agent-team/README.md:134`、`lib/index.js:478`；写入走 `appendAndFlush(root, task)` 追加 `team/task` v2 并等待 flush，flush 失败抛 `TEAM_TASK_PERSISTENCE_UNCONFIRMED`（`README.md:140`、`lib/index.js:66-75`）。

**`writeScopes` 仍是建议性提示，不拦任何写入**：重叠只在投影里 `warnings.add("write scopes overlap with …")`，「Warnings never block operations」`[SRC-DSH]` `dsh-agent-team/README.md:77,196`、`lib/index.js:163`。这是全册最容易误读的一条——**毕业后它依然不提供互斥**。

**毕业后原样保留的三条核心限制**：单进程共享工作区（无 worktree、远端成员、合并或文件锁）、建议性 `writeScopes`、**不自动释放任务 owner**（不活跃/中断/退出/失败均不释放），且通知仅达本机活成员、任务更新不会唤醒 `wait_agent` `[SRC-DSH]` `dsh-agent-team/README.md:81,195-202`。

## 2. 样本怎么偏离

| 样本 | 分级 | 偏离点 | 代价 |
|---|---|---|---|
| [`01-agent-teams`](./samples/01-NanmiCoder-dsh-agent-teams.md) | **典型** | 把权威搬回磁盘 `<workspace>/.agent-teams/team.json`；idle 边沿调度；ack 在准入时；Web 路由 503 fail-closed（`0.1.30`） | 进程内锁，跨进程即覆盖写（R4a）；`0.3.0-rc.4` 去 `prepareContinuable` 待实装核 |
| [`04-agent-team`](./samples/04-limuyang2-agent-team.md) | **典型** | 成员＝独立根 Agent（禁 `parentSession`），roster 落 `storageDomain` 5 表 | 无父子上下文；peer 钉 `^0.1.1-rc.2`（blocked） |
| [`10-expert-mode`](./samples/10-Asher-2000-dsh-expert-mode.md) | **典型** | 不写插件：团队结构全在静态 composition 的 17 条工具行里 | `0.2.x`/`0.3.0-rc.4` 无 preset 声明 → 静默不挂载（blocked） |
| [`02-team-gui`](./samples/02-toolclub-dsh-agent-team-gui.md) | 变体 | 产品化 runtime：pre-step 派工 + Run Center | 无检查点，重启即 interrupted；21 peer 钉 0.1.5 + `toolFilter/persona` 已移除（blocked） |
| [`05-teams-x`](./samples/05-Mlte0907-dsh-teams-x.md) | 变体 | 质量门自动派生返工；跨进程锁在未发布源码 | 发布物 0.2.0 只有进程内队列（R4b/R5）；0.11.5 从未发布（blocked） |
| [`12-eteams`](./samples/12-2507483326-dsh-eteams.md) | 变体 | SQLite + 领队拆任务；persona 走请求参数 | 该参数仅 0.1.x 成立（blocked） |

> **延伸参照**：[`DSH-taskboard`](../../../_digested/view_workflow/multi-agent/02-dsh-taskboard.md)（SQLite 唯一索引 + `requireHuman` 锁 `done` + `dsh-goal` 认领，但缺 `busy_timeout` 跨进程 0 ms 报错）、`Jon-Gaara/dsh-agent-orchestrator`（Router 零执行工具 / Worker 屏蔽路由工具硬分裂 `[DOC]`）与 `BioAIEvolu/dsh-superagent-ptc`（preset-first 叠加原生 PTC/Goal/Teams `[DOC]`）见 [`encyclopedia` §2.1](../encyclopedia.md#21-延伸参照系主动式代理与治理型协作)。

## 3. 三条判据

1. **权威状态只能有一个。** 放会话日志 → 可重放、可 fork、随会话走；放自有文件 → 可跨进程读，但要自己解决并发与崩溃恢复。**两个都当真源就是覆盖写的来源**（01 的磁盘 + 内存、05 的锁 + 文件）。
2. **`writeScopes` 不是锁，要拦写只有两条路。** 一是 `tools/pre-execute` 返回 deny（见 coordination 家族篇），二是 worktree 物理隔离。指望任务板字段互斥，会在第一次并发写时失效。
3. **owner 必须有人释放。** 原生明说不会自动释放；失败、退出、崩溃后都要插件自己回收，否则任务永久 `in_progress`，只能人工 `--force`。

## 4. 失效与开放问题

- **进程内锁跨进程即失效**：01 的锁只在同一进程；05 的跨进程文件锁只串行写、不解决归属。
- **孤儿与停驻**：成员创建半成功会留下「会话在、名单不认」；owner 不释放会留下永占任务。
- **假恢复**：记录还在不等于控制面还在（[`05-failure-modes`](./05-failure-modes.md)）。
- `[OPEN]` `agent/status` 的精确语义（`idle`/`running` 之外的空闲判定）、跨进程同时改 roster 的实际顺序、真实写入下 `writeScopes` 重叠的漏拦率。**下次核法**：用确定性试验台（B2）两进程同时 CAS 同一 task，记录谁先提交。

## 5. 读法

[`01-roster-and-captain`](./01-roster-and-captain.md) → [`02-scheduling`](./02-scheduling.md) → [`03-mailbox-and-ack`](./03-mailbox-and-ack.md) → [`04-taskboard-and-gates`](./04-taskboard-and-gates.md) → [`05-failure-modes`](./05-failure-modes.md)。

## 证据与边界

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `dsh-agent-team` 毕业后弃历史 roster/mailbox 投影，任务权威仍在 Lead 会话日志 | `[SRC-DSH]` | `dsh-agent-team/README.md:142,150`、`lib/index.js:66-75` | 只覆盖 `0.3.0-rc.4` 原生 Team |
| 任务 CAS 用 `expectedRevision`，冲突抛 `TEAM_TASK_STALE_REVISION` | `[SRC-DSH]` | `dsh-agent-team/README.md:134`、`lib/index.js:478` | 只保证单进程内 CAS |
| `writeScopes` 仍只告警不拦写 | `[SRC-DSH]` | `dsh-agent-team/README.md:77,196`、`lib/index.js:163` | 投影告警，不是强制执行 |
| 原生仍不自动释放 owner、不支持跨进程、与 `dsh-tool-subagent-control` 合流 | `[SRC-DSH]` | `dsh-agent-team/README.md:81-83,195-202`、`dsh-base/cordis.patch.yml:387-410` | 随版本可能演进 |
