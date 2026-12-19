---
title: "CHECKLIST · 多 agent 方案上线前自检"
domain: agent-collab
kind: guide
positioning: "十六项检查，按决策/状态/冲突/收敛/主动触发与隔离/成本/分发分组，每项都写「怎么核」。"
read_when: "要把一个多 agent 方案放进真实工作流之前；或评审别人的协作设计。"
status: living
updated: 2026-12-19
budget: 110
---
# 多 agent 方案上线前自检

> 每项都给**怎么核**。核不了的项就是 `[OPEN]`，不要当通过。

## 决策

- [ ] **先回答「单 agent（含原生 `dsh-goal` 256 轮续跑）够不够」。** 核：写出三样买点（并行上下文/独立验证/异构角色）各占不占；一样不占就停，回单 agent 或 `dsh-goal`。
- [ ] **写下「什么情况下否决这个方案」。** 核：能举一个具体任务，说清它为什么不该用多 agent，以及它是「聊天内派生」还是「外部事件驱动工单」。

## 状态

- [ ] **权威状态唯一。** 核：任务板 / 证据 / 消息 / 成员（`0.3.0-rc.4` 原生 Team 已弃独立 roster/mailbox，复用 subagent 树）各写一个 owner；找出所有第二真相源。
- [ ] **并发写有跨进程串行与耐久边界。** 核：两进程同时写同一记录看是否丢更新（照 R4）；单机文件是否套 `dsh-atomic-write` `withFileLock`（并认领其无 `fsync`、限单机 PID 命名空间）；SQLite 是否配 `PRAGMA busy_timeout`（防 0 ms `database is locked`）。
- [ ] **锁或租约带归属与 fencing。** 核：让锁过期再接管，原主再写会发生什么；写路径有没有单调 epoch/revision（注意任务板 CAS 不护文件写路径）。
- [ ] **owner 与验收权边界明确。** 核：崩溃 / 退出 / `interrupt_agent` 三条路径谁回收 owner；最终 `done` 态是模型自判还是由后端 `requireHuman` / 不可变证据快照（如 `DSH-taskboard`/`odai`）硬锁。

## 冲突与角色边界

- [ ] **拦截与角色分裂落在结构层，不靠提示词。** 核：写冲突 `pre-execute` deny 覆盖了哪些工具（含 shell 重定向吗）；Router/Worker 是否用工具掩码硬隔离（如 Router 零执行工具、Worker 屏蔽路由工具），验收 child 是否限制为只读工具集。
- [ ] **隔离方式与代价写清。** 核：用 worktree 还是共享 checkout；worktree 只带已提交文件，未跟踪状态怎么处理；确认是否把 `writeScopes` 误当互斥锁。

## 收敛与主动触发

- [ ] **消息与外部触发不静默丢件。** 核：同一消息投两次接收方执行几次；外部源并发到达时（如 `dsh-schedule.submit` 遇 `SOURCE_TASK_BUSY`）是排队、拒绝还是重试；没有幂等键/离线队列就写「不保证」。
- [ ] **结果回传与空闲审批通道明确。** 核：父不在线时消息去哪——拒绝、排队、还是落盘；后台/空闲 Worker 卡在工具审批时，有没有独立审批面（避免对话审批 UI 够不到 Worker）。
- [ ] **恢复 ≠ 重跑。** 核：重启后剩什么控制面；恢复要过哪几道校验（checkpoint / authority / template hash / `SnapshotProof`）；`dsh-goal` 重启后默认 disarm 需人工显式 resume。

## 成本与观测

- [ ] **三层额度写清。** 核：宿主池（`maxDepth`/`maxActiveSubagents`）、编排上限（节点/时长/`maxGoalRounds`）、预算（token/人工）各是多少，超了报什么。
- [ ] **指标能按任务拉出。** 核：token、重投、stale、人工介入四项，分别从哪个字段/事件读。
- [ ] **失败可读。** 核：`denied` / `stale` / `blocked` / `TEAM_TASK_PERSISTENCE_UNCONFIRMED` 分别在哪查；查不到就是不可读。

## 分发与证据

- [ ] **装得上、版本契约匹配。** 核：`npm view` 有包（非仅源码/非 `off-registry`）、peer 覆盖 `0.3.0-rc.4`（核对 `continuable: true` 与 `agentPreset`，避免 0.1.x `toolFilter/persona` 阻断或静默退化）、装完要重启还是刷新。
- [ ] **关键结论可复现。** 核：每条机制断言有 R 号或 `文件:行号`；没有就标 `[OPEN]`，不进 BORROW。

## 证据与边界

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| 十六项覆盖三笔税 + 结构分裂 + 主动触发 + 成本 + 分发 | `[OBS]` | 本册 18 样本、R0–R7 与 `0.3.0-rc.4` 包契约 | 清单是下限，不是全部 |
| 「怎么核」均可执行 | `[RUN]`/`[SRC-DSH]` | 各项内联方法 | 部分需要真实双进程或外部源环境 |
