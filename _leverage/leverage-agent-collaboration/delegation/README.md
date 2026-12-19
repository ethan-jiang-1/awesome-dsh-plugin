---
title: "主-子委派：一条委派怎么发生、能不能续、结果怎么回"
domain: agent-delegation
kind: index
positioning: "家族篇：原生三形态与三条回传通道、三个样本的偏离、三条判据、失效边界。"
read_when: "要设计主-子委派，或判断一个委派插件改的是哪条接缝。"
status: living
updated: 2026-12-19
budget: 125
---
# 主-子委派：一条委派怎么发生

> 本家族篇固定四段：**原生怎么做 → 样本怎么偏离 → 三条判据 → 失效与开放问题**。样本细节在卡，证据在 memo。

## 1. 原生怎么做（`@deepseek-ai/dsh@0.3.0-rc.4`）

**三种「子代理」，由一次 `startActivation` 分流**：

| 形态 | 入口 | 能否继续 | 关键约束 |
|---|---|---|---|
| 本地 spawn | in-process provider（`continuable: true`） | 可续：接受后续消息、可冷恢复 | 预留 `childId` 只对本地有效 |
| 本地 fork | fork 后端 + 预留 `childId` | 可续（继承父上下文） | 与 spawn 同一 dispatch 分支 |
| 外部执行 | external provider（ACP/SDK 等） | **一次性**：只暴露一次执行 | 不返回 `messageId`，`interrupt_agent` 永久停止 |

分流点是一行：`if (provider.continuable === true) return manager.startLocal(...)` `[SRC-DSH]` `dsh-subagent/lib/index.js:3387`（取代了 0.2.x 的 `prepareContinuable` 检查）。**有 `continuable: true` 就走本地**。

**深度与容量是宿主池，不是插件 roster**：

- `maxDepth` 默认 **1**、`maxActiveSubagents` 默认 **8**（zod `.default(1)` / `.default(8)`）`[SRC-DSH]` `dsh-subagent/lib/index.js:3320-3321`；超深抛 `SubagentDepthError`（`:245-252`）。
- 容量按 activation 树共享；耗尽抛 `ACTIVATION_LIMIT_REACHED` 不排队（`:1167`）。

**启动请求面仍无 `persona` / `toolFilter`**：`SubagentCapabilities` 仅有 `agentOptions`/`agentPreset`/`outputSchema`/`depthLimit` 四键 `[SRC-DSH]` `dsh-subagent/lib/types/types.d.ts:129-132`，`dsh-tool-subagent` 对 config 里的 `persona`/`toolFilter` 直接抛错（`lib/index.js:308`）。persona 与工具策略的合法路径是 Agent Preset。

**全树控制与结果回传（已与 `dsh-agent-team` 合流）**：`dsh-tool-subagent-control` 提供 `send_message` / `list_agents` / `wait_agent` / `interrupt_agent`（`dsh-base` 默认 `interrupt: false`），成员按全路径名（`lead`、`reviewer/checker`）全树通信，但**仍无持久 parent mailbox**：进程本地驻留，要求活 root 在线，崩溃可丢未落日志消息 `[SRC-DSH]` `dsh-subagent/README.md:268-269`、`dsh-tool-subagent-control/README.md:47,202`。

## 2. 样本怎么偏离

| 样本 | 分级 | 偏离点 | 代价 |
|---|---|---|---|
| [`16-route-pin`](./samples/16-tkaiz0406-dsh-subagent-route-pin.md) | **典型** | 包装 provider + 在 `startActivation` 钩子写 `agentOptions`，按 label 开例外 | 0.2.x 上钩子是唯一生效点；`0.3.0-rc.4` 改 `continuable: true` 后包装器需复核 |
| [`15-subagent-models`](./samples/15-Garybot126-dsh-subagent-models.md) | 变体 | 在 `agent/request` 上覆写 child 的 provider/model/effort | README 声称的 preset 优先级与模型校验在实现里不存在 |
| [`17-fork-lite`](./samples/17-aleskxyz-dsh-subagent-fork-lite.md) | **典型** | 截断 fork：只 seed 最近 N 个完成 turn，再重编号 | 截断后不能复用父 KV cache；peer/capabilities 不含 `0.2.x`/`0.3.0-rc.4` 且已在 `edb224dca` `off-registry`（blocked） |

**分水岭**：15 与 16 做的是同一件事（子代理模型路由），但 15 改请求、16 改 dispatch 前的钩子。另需对照 `Jon-Gaara/dsh-agent-orchestrator` 的 **Router/Worker 结构性工具分裂**（Router preset 零执行工具、Worker 屏蔽路由工具）与 `orziz/odai` 的职责路由（角色策略/模型映射/dispatch 三分离）。

## 3. 三条判据

1. **先判可续性，再选形态。** 要追问、要冷恢复 → 本地；只要一次结果 → 外部。`childId` 预留与 `messageId` 只在本地分支存在。
2. **路由与覆盖钉在 `startActivation`。** 不要假设 `provider.start` 会跑：`0.3.0-rc.4` 在 `provider.continuable === true` 时走 `startLocal`（`3387`）。写路由前先核对当前宿主的分流契约。
3. **结果回传选通道，别假设邮箱。** await 拿最终值、`delivery:'parent'` 拿通知、`sendMessage` 拿 inbox——三条通道的可靠性不同；父不在线时第三条会拒绝。

## 4. 失效与开放问题

- **深度默认 1**：想要「子代理再派子代理」必须显式抬 `maxDepth`，抬了就是自己的容量治理责任。
- **权限启动时固定**：会话内不能扩权；需要审批的操作在子代理里自动拒绝（[`01` §3](./01-host-contract.md)）。
- **无 durable parent mailbox**：把「结果自动回到父」当保证会丢消息。
- `[OPEN]` 外部 provider 的真实中断语义、冷恢复时 persona 的实际注入、容量耗尽后的用户可见错误。**下次核法**：用 ACP 外部 provider 跑一次中断，再读 `subagent/catalog` 投影。

## 5. 读法

[`01-host-contract`](./01-host-contract.md)（契约）→ [`02-fork-and-resume`](./02-fork-and-resume.md)（创建语义）→ 样本 16 → 17 → 15（变体）。

## 证据与边界

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `maxDepth` 默认 1、`maxActiveSubagents` 默认 8 | `[SRC-DSH]` | `dsh-subagent/lib/index.js:3320-3321`（`0.3.0-rc.4`） | zod 默认值，可被配置覆盖 |
| 本地/外部由 `provider.continuable === true` 分流 | `[SRC-DSH]` | `dsh-subagent/lib/index.js:3387`、`dsh-subagent-spawn-in-process/lib/index.js:27` | 取代 0.2.x 的 `prepareContinuable` |
| 启动请求无 persona/toolFilter | `[SRC-DSH]` | `dsh-subagent/lib/types/types.d.ts:129-173`、`dsh-tool-subagent/lib/index.js:308` | 合法路径是 `agentPreset` |
| 进程本地驻留、无持久 parent mailbox | `[SRC-DSH]` | `dsh-subagent/README.md:268-269`、`dsh-tool-subagent-control/README.md:202` | 需活 root 在线 |
| 16 在 0.2.x 生效的是钩子而非 `provider.start` | `[SRC-DSH]`/`[SRC-TARGET]` | 16 memo + `dsh-subagent` 分流路径 | `0.3.0-rc.4` 实装待复核 `[OPEN]` |
