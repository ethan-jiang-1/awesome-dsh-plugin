---
title: "宿主契约：主-子代理能做什么、不能做什么"
domain: agent-delegation
kind: playbook
positioning: "dsh-subagent 0.3.0-rc.4 的委派契约：spawn/fork/外部执行、深度与容量、权限固定、全树控制与消息权威。"
takeaway: "先分清本地可续（continuable: true）与外部一次性；深度/容量是宿主池，权限启动固定，全树通信归 tool-subagent-control。"
read_when: "要设计主-子委派，或判断一个委派插件到底改的是哪条接缝时。"
status: observed
updated: 2026-12-19
---
# 01 · 宿主契约：主-子代理

> 这一章只写 DSH **`0.3.0-rc.4`** 安装树里能核到的委派契约。生态样本的做法在 `samples/`；宿主没承诺的行为一律 `[OPEN]`。

## 1. 三种“子代理”

| 形态 | 入口 | 能否继续 | 典型用途 |
|---|---|---|---|
| 本地 spawn | `startActivation({provider, childId, ...})`（in-process provider） | 可续：本地 child 接受后续消息、可冷恢复 | 子任务、可追问成员 |
| 本地 fork | fork 后端 + 预留 `childId` | 可续（继承父会话） | 复制上下文继续 |
| 外部执行 | `startActivation` 的 external provider | **一次性**：只暴露一次执行，拒绝继续 | ACP/SDK/Codex/Claude Code |

`startActivation` 按 `provider.continuable === true`（取代 0.2.x 的 `prepareContinuable`）分流本地与外部分支（`dsh-subagent/lib/index.js:3387`）；只有本地 child 允许预留 `childId` 并保证 `messageId`。

## 2. 深度与容量

| 约束 | 默认 | 语义 |
|---|---|---|
| `maxDepth` | **1** | 只允许直接子代理；显式 tool depth 可覆盖；0 关闭委派 |
| `maxActiveSubagents` | **8** | 每棵 activation 树共享池；根父不占槽；创建/冷恢复先预留再物化；耗尽不排队 |

来源：`dsh-subagent/lib/index.js:1167,2095,3320-3321`（zod `.default(1)` / `.default(8)`）。**容量是宿主池，不是插件的 roster 上限**；两者相同只是默认值，不是同一约束。

## 3. 权限在启动时固定

- 子代理的权限范围在启动时固定，会话内不能扩大；需要审批的操作**自动拒绝**（`dsh-subagent/README.md:239-244`，注入的 `subagent:delegation` 运行上下文声明）。
- `agentOptions` 可覆盖 provider/model/reasoningEffort/outputTokens，但需要 provider 声明 `capabilities.agentOptions`（`lib/types/types.d.ts:129-173`）。
- `agentPreset` 可独立于父 composition；省略则加入父当前 preset；fork 与外部后端拒绝该选项。

**常见误解**：把 `persona` / `toolFilter` 当启动参数。`0.3.0-rc.4` 的 `SubagentCapabilities` 仅有 `agentOptions`/`agentPreset`/`outputSchema`/`depthLimit` 四键（`lib/types/types.d.ts:129-132`）；`dsh-tool-subagent` 对 config 中的 `persona`/`toolFilter` 直接抛错（`lib/index.js:308`）。persona 与工具策略的合法路径是 Agent Preset。

## 4. 结果回传的三条通道

1. **`activation.result`**：调用方 await 的最终结果；teardown 失败只影响 `dispose()`，不替换已捕获结果（`lib/types/types.d.ts:40-51`）。
2. **父通知（settlement notice）**：`delivery:'parent'` 时，模型收到完成通知；通知可能重复，插件常做去重。
3. **持久邮箱/会话事件**：本地 child 有 inbox，消息经 `agent/inbox/spliced` 持久化；但**不是**“结果自动进父邮箱”。

**没有 durable parent mailbox**：进程本地驻留，跨进程需持久邮箱与租约协议；崩溃可能丢失已接收但未落会话日志的消息（`dsh-subagent/README.md:268-269`）。

## 5. 全树控制与消息权威

- 发送者身份来自日志里的 `source.senderSessionId` + 树归属检查，不来自消息文本。
- `0.3.0-rc.4` 的 `dsh-tool-subagent-control` 将 `send_message` / `list_agents` / `wait_agent` / `interrupt_agent`（`dsh-base` 默认 `interrupt: false`）开放给整棵子代理树（与毕业的 `dsh-agent-team` 共用）：活 root 与驻留可续子代理可按路径名（`lead`、`reviewer/checker`）全树互发，目标离线则仅恢复目标自身；`interrupt_agent` 仅祖先可调，本地目标仅停当前 turn，外部目标永久终止（`dsh-tool-subagent-control/README.md:47-51,202`）。
- 没有“冒充他人发送”的参数面；控制面工具把 `exec.agent` 同时作为 sender 与 authority。

## 6. 借用与判定

1. 你的“子代理”是本地可续还是外部一次性？后者不能追问、不能续聊。
2. 深度/容量是宿主池还是插件自己记账？有没有预留-物化顺序？
3. 权限/模型/preset 在启动时定死还是可中途改？改的代价是什么？
4. 结果走调用帧、父通知还是邮箱？父不在时消息丢还是排队？

## 证据与边界

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `maxDepth` 默认 1、`maxActiveSubagents` 默认 8 | `[SRC-DSH]` | `dsh-subagent/lib/index.js:1167,3320-3321` | zod 默认值；用户/配置可覆盖 |
| 本地/外部由 `provider.continuable === true` 分流 | `[SRC-DSH]` | `dsh-subagent/lib/index.js:3387`、`dsh-subagent-spawn-in-process/lib/index.js:27` | 取代 0.2.x 的 `prepareContinuable` |
| 权限启动时固定、需审批操作自动拒绝 | `[SRC-DSH]` | `dsh-subagent/README.md:239-244`（`subagent:delegation` 注入声明） | 未在真实审批场景实测 |
| `SubagentCapabilities` 无 persona/toolFilter，配置即抛错 | `[SRC-DSH]` | `dsh-subagent/lib/types/types.d.ts:129-173`、`dsh-tool-subagent/lib/index.js:308` | 合法路径为 `agentPreset` |
| 进程本地驻留、无持久邮箱；全树控制与 `interrupt_agent` 规则 | `[SRC-DSH]` | `dsh-subagent/README.md:268-269`、`dsh-tool-subagent-control/README.md:47-51,202` | `dsh-base` 默认 `interrupt: false` |

**未验证**：外部 provider 的真实中断语义、冷恢复时 persona 的实际注入效果、容量耗尽后的用户可见错误，均 `[OPEN]`。
