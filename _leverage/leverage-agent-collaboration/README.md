---
title: "Agent 协作册：主-子、团队、流水线、跨界"
domain: agent-collab
kind: index
positioning: "独立册入口：四家族 + 横向协调卷 + 主动式代理参照；18 个样本按主家族归位，基线同步 DSH 0.3.0-rc.4。"
read_when: "要判断自己的多 agent 方案属于哪类、怎么选型；或第一次进本册。"
status: living
updated: 2026-12-19
---
# Agent 协作册

> **标语**：*Who collaborates with whom, who owns the state, who converges?*
> **基线**：`edb224dca`（Sync 0009，16,390 条，2026-12-19）/ **`@deepseek-ai/dsh@0.3.0-rc.4`**（388 包，`dsh-agent-team` 已毕业并合流 `dsh-tool-subagent-control`，另内置 `dsh-atomic-write` `withFileLock`、`dsh-goal`、`dsh-schedule`）。
> 同样是不改上游，协作方案的分水岭不在“能开几个 agent”，而在**状态寄生在哪、冲突谁裁决、崩了谁收敛**。

## 0. 六个入口

| 你要 | 去哪 | 拿到 |
|---|---|---|
| **选型**：我的方案属于哪类 | [00-map §5 判定树](./00-map.md#5-判定树) | 四家族判定 + 三笔税 |
| **选路线**：用原生接缝还是自建 | [reference/SEAMS](./reference/SEAMS.md) → [COMPAT](./reference/COMPAT.md) | 六条立场 + 接缝矩阵 + 兼容性墙 |
| **抄做法**：按任务找最小集 | [BORROW](./BORROW.md) | 家族路由 + 最小集 + 回源纪律 |
| **查样本**：横向比较 18 个样本 | [encyclopedia](./encyclopedia.md) | 主家族/交叉角色/证据链 |
| **研究/复核**：新增或复审一张卡 | [research/RESEARCH](./research/RESEARCH.md) → [BACKLOG](./research/BACKLOG.md) | 三道门、五步取证、分诊结果 |
| **上线前**：自检与反模式 | [practice/CHECKLIST](./practice/CHECKLIST.md) → [TRAPS](./practice/TRAPS.md) | 16 项核对法 + 18 条反例 |

## 1. 四家族 + 横向卷

| 卷 | 一句话问题 | 已有样本 |
|---|---|---|
| [delegation 主-子代理](./delegation/README.md) | 一次委派怎么发生、能不能续、结果怎么回 | 15/16/17 |
| [teams 团队](./teams/README.md) | 多成员如何编队、调度、共享任务板 | 01/02/04/05/10/12 |
| [pipelines 流水线](./pipelines/README.md) | 控制流怎么写、重放/暂停/幂等怎么做 | 03/11/18 |
| [crossing 跨会话/实例/机器](./crossing/README.md) | handoff、broker、远端 worker、房间 | 06/08/09/13/14 |
| [coordination 横向](./coordination/README.md) | 状态归属、冲突裁决、失败收敛、容量 | 07 + 跨家族对照 |

## 2. 怎么读（只挑一条）

- **要搭团队**：teams 的样本卡（先读 01 与 04 的对照，并先核对 `0.3.0-rc.4` 已毕业的原生 `dsh-agent-team`）→ coordination 的三笔税 → BORROW 最小集。
- **要搭流水线**：pipelines 的 03（代码即编排）、11（worktree lane）与 18（声明式 DAG + checkpoint）。
- **要跨机/跨会话**：crossing 的 06/08/09/13/14 → 先确认“替换的是会话还是进程”。
- **要接外部事件/主动式代理**：先区分「聊天内派生子代理」与「事件驱动外部工单（Proactive Agent / Superagent + `SourceKind` 契约）或 Router/Worker 结构性工具分裂」（见 [00-map §5](./00-map.md#5-判定树) 与 [encyclopedia §2.1](./encyclopedia.md#21-延伸参照系主动式代理与治理型协作)）。
- **要评审**：00-map §5 判定树 + coordination 的三问（状态/冲突/收敛）。

## 3. 与其他册的边界

| 主题 | 归哪册 |
|---|---|
| 质量门禁、证据回执、完成判据 | [`../leverage/lever-prove-output/`](../leverage/lever-prove-output/README.md) |
| 权限、审批预算、沙箱、网络准入 | [`../leverage/lever-draw-limit/`](../leverage/lever-draw-limit/README.md) |
| 插件/profile/独立壳的产品化 | [`../leverage-reshape-product/`](../leverage-reshape-product/README.md) |
| 外部事件源准入、工单与 Mandate 体系（主动式代理） | [`../../_digested/view_proactive_agent/README.md`](../../_digested/view_proactive_agent/README.md)（本册做协作对照） |
| 协作结构、状态、冲突、失败收敛 | **本册** |

## 证据与边界

- 迁移自 `leverage/lever-cross-boundary`：14 个既有样本与 memo 一一保留，另新增 15/16/17/18（共 **18 个样本**，见 [catalog](./catalog.md)）；2026-12-19 同步 `edb224dca` / `DSH 0.3.0-rc.4` 并补入主动式代理与治理协作参照系。
- 证据规约：[EVIDENCE](./EVIDENCE.md)；研究规程与分诊：[research/RESEARCH](./research/RESEARCH.md) · [BACKLOG](./research/BACKLOG.md)；空白区列入 [00-map §11](./00-map.md#11-空白区后续批次)。
