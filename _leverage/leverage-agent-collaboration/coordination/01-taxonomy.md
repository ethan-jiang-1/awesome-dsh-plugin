---
title: "拓扑谱：四道边界与它们各自的税"
domain: agent-coordination
kind: playbook
positioning: "协作域的第一张卡：用「跨了哪道边界」给任何协作插件定位，并列出每道边界的税。"
takeaway: "四道边界 + 三笔税；生态不是填坑，是换一张表重画。"
read_when: "判断一个协作插件属于哪类；或写多 agent 功能前先确认它会碰上哪笔税。"
status: observed
updated: 2026-12-19
---
# 01 · 拓扑谱：四道边界与它们各自的税

> **状态**:`observed` · **基线**:DSH `0.3.0-rc.4`（388 包）· 名单 @ `edb224dca`（Sync 0009，16,390 条，2026-12-19）· **样本**:18 张协作卡 + 5 类主动式/治理延伸参照
> **一句话**:从“一个 agent”到“一支团队”要跨四道边界。**每跨一道，新增的不是能力，而是三笔税：状态归属、冲突裁决、失败收敛。**

> **2026-12-19 修订**:同步 `@deepseek-ai/dsh@0.3.0-rc.4`——`@deepseek-ai/dsh-experimental-agent-team` 已毕业为 `@deepseek-ai/dsh-agent-team` 并与 `dsh-tool-subagent-control`（含 `interrupt_agent`）合流，不再禁用 subagent 工具，改弃历史 roster/mailbox 投影；补入原生 `dsh-goal`（256 轮续跑）、`dsh-schedule`（定时 + `submit` 本地 Source）、`dsh-atomic-write` `withFileLock`；新增「聊天内派生子代理 vs 主动式代理（Superagent / `SourceKind` 工单）与 Router/Worker 结构性工具分裂」对照。样本深读见 [02](02-mechanisms.md) 与 [样本百科](../encyclopedia.md)。

## 1. 命题

> 协作的难点不在派活，在**状态放在哪一层、失败在哪一层收敛**。官方在边界 2（同工作区多成员）留下的 7 条已知限制里最要命的三条——共享 checkout、单进程、owner 不自动释放——是生态插件真正在赛跑的对象；但生态的选择不是「填坑」，而是**换一张表重画**：谁要成员异构配置，谁就必须自己造 roster。

可证伪点：如果存在一批插件**根本不需要回答状态归属**就实现了稳定协作，命题不成立。

## 2. 杠杆点

| 边界 | 跨越的东西 | 阶梯级 | 供给(证据) |
|---|---|---|---|
| 0 同 agent | 无 | — | 全部 |
| 1 同进程父子 | 上下文 + 结果 | 5(seam backend)+6(preset) | `subagent` 259 条、`子代理` 189 条 `[CAT]` |
| 2 同工作区多成员 | 文件 + 任务 + 消息 | 6(bundle) | `team` 102 条、`团队` 59 条、`captain` 5 条 `[CAT]` |
| 3 跨进程/跨机 | 身份 + 传输 + 信任 | 7(protocol) | `relay` 81 条、`handoff` 73 条、`worktree` 45 条、`mailbox` 8 条 `[CAT]` |

> 检索式:(2026-10-31 冻结基线,单标、描述原文命中)。旧稿的「`subagent` 文件名 49 条 / `team` 36 条 / `remote` 62 条」是文件名口径,与本表描述口径不可比,已整表替换。

**关键不对称**:边界 0 在 `0.3.0-rc.4` 已原生自带 `dsh-goal`（256 轮单目标自主续跑）与 `dsh-schedule`（定时 + 本地 Source 唤醒）；边界 1 是 DSH **免费给的**（且在 `0.3.0-rc.4` 与 Team 合流）；边界 2 的 `dsh-agent-team` 已从实验包毕业，但**三条硬限制原样保留**；边界 3 官方仍只给**协议原语**（网关、ACP、worktree），不给现成的“跨机团队”或“外部事件工单总线”。

## 3. 机制：每一道边界收什么税

### 边界 1 · 同进程父子 `[DSH]`

**白送的东西**:挂上 `dsh-subagent` + 本地后端 + `dsh-tool-subagent` + `dsh-tool-subagent-control`（`send_message` / `list_agents` / `wait_agent` / `interrupt_agent`，`dsh-base` 中 `interrupt` 默认 `false`），agent 就能委派并全树按名通信。本地 spawn/fork（`provider.continuable === true`）**保留持久会话，可继续**；ACP / DSH SDK / Codex / Claude Code 是**一次性**执行，只暴露一次，拒绝继续输入。

**三道暗税**:

| 税 | 具体 | 出处 |
|---|---|---|
| 深度 | `maxDepth` 默认 **1**——只有直接子代理，子代理不能再雇人。深度以父 session header 为**单调下限**,被 resume 的子代理不能从零重新计深度 | `dsh-subagent/lib/index.js:245-268,3320` |
| 容量 | `maxActiveSubagents` 默认 **8**，每棵 activation 树共享;根父不占槽;创建与冷恢复**先预留再物化**;**耗尽不排队**,直接 `ACTIVATION_LIMIT_REACHED` | `dsh-subagent/lib/index.js:1167,2095,3321` |
| 权限 | 子代理的权限范围**在启动时固定，会话内不能扩大**;`approval` 需要审批的操作**自动拒绝**是机制强制,不只是提示词 | `dsh-subagent/README.md:239-244` |

容量不排队这一条值得单独说：官方给的理由是死锁规避（等待后代的父代理不能再等自己占住的槽），代价是**父代理必须自己实现重试与排队**——生态里那一批“模型路由 / 名额监控”插件，本质上都是在补这层调度。

“可续”也不是容器属性而是**后端能力**：`0.3.0-rc.4` 的 `startActivation` 按 **`provider.continuable === true`**（取代了 0.2.x 的 `prepareContinuable`）分流本地与外部分支（`dsh-subagent/lib/index.js:3387`），非本地后端传保留 `childId` 直接抛 `UNSUPPORTED_CAPABILITY`。ACP / DSH SDK / Codex / Claude Code 等进程外 provider 因此只有一次性执行，`interrupt_agent` 明确写着「External executions stop permanently and cannot receive follow-ups」（`dsh-tool-subagent-control/README.md:51`）。

**结果怎么回**:`delivery: 'parent'` 在**结算之后**发一条 user-role 完成通知（含子代理非空最终文本块与 `Structured result:` 结构化输出块,reasoning 与非文本块被排除）；`delivery: 'caller'` 不发通知，由工作流 await 收集。**父代理看到的是子代理的最终文本，不是过程**——正因为过程不可读,`dsh-agent-teams` 才要求成员把报告**写进队长的邮箱与任务记录**,而不是靠“读子代理最后一句话”。

### 边界 2 · 同工作区多成员 `[DSH]`

`0.3.0-rc.4` 中，`@deepseek-ai/dsh-experimental-agent-team` 已**毕业**为 **`@deepseek-ai/dsh-agent-team`**（配 `dsh-tool-agent-team`、`dsh-client-ui-agent-team`，由 `dsh-base` 与 `dsh-web-app` 默认装配，但新会话默认 `defaultEnabled: false`，在模型菜单开关并落 `team/mode` 事件）。架构上有两处关键收束：
1. **不再维护第二套成员与信箱权威**：投影直接忽略历史 `team/member`、`team/message/queued`、`team/message/delivered` 记录且不保留负载（`dsh-agent-team/README.md:142,150`），成员发现、命名通信、等待与中断全部收归 `dsh-subagent` + `dsh-tool-subagent-control`（`README.md:65,69,81-83`）。
2. **任务板元数据依然很硬**：完整版本快照 `team/task`（v2）落活 root 会话日志并 `await flush`（失败抛 `TEAM_TASK_PERSISTENCE_UNCONFIRMED`，`README.md:140`、`lib/index.js:66-75`），每次变更强校验 `expectedRevision` → 冲突抛 `TEAM_TASK_STALE_REVISION`（`README.md:134`、`lib/index.js:478`），删除留墓碑保 `task-<n>` id 稳定。

**但毕业没有取消边界 2 的核心限制**（`dsh-agent-team/README.md:77,194-202`，逐字核对），最要命的三条仍是三笔税：

| 官方原话（`0.3.0-rc.4`） | 中译 | 这意味着什么 |
|---|---|---|
| **One process** — members can observe shared filesystem edits; this package provides no worktree, remote member, merge, or filesystem lock. | 单进程共享文件系统——成员实时看到彼此修改；本包不提供 worktree、远端成员、合并或文件锁 | 文件冲突**没有任何机制裁决**；单机文件读改写互斥要另套 `dsh-atomic-write` `withFileLock` |
| **Advisory write scopes** — Warnings never block operations; Bash, formatters, code generators, and direct external writers can bypass filesystem version checks. | 建议性写范围——告警永不阻断操作；Bash、格式化器、代码生成器与外部写者可绕过文件检查 | `writeScopes` 仅在投影里 `warnings.add`（`lib/index.js:163`），不是写锁 |
| **No automatic ownership release** — inactivity, interruption, process exit, and failed work do not release a task owner. | 不自动释放任务归属——不活跃、中断、进程退出与失败都不会释放 owner | 任务卡住仍需 Lead 显式回收，失败收敛这笔税继续留给生态 |
| **Notices reach live local members only** — cold members are not restored, and idle members remain idle until explicitly resumed. | 通知只达本机活成员——不冷恢复，空闲成员需显式 `send_message` 唤醒 | 任务变更不会结束 `wait_agent`，也无离线投递保证 |

**所以边界 2 的真实图景**:官方把**协作元数据**做得很硬（CAS、日志派生、tombstone 保 id），把**工作区与生命周期**留成空白。生态插件的分工因此非常清楚——

- 一拨人补**文件隔离**:`worktree` 45 条样本（`february2015/dsh-taskswarm` 等）
- 一拨人补**调度与回收**:`team` 102 条、`captain` 5 条
- 一拨人干脆**绕过官方团队**,自己实现 roster——但“补上空白”这个说法需要修正:**三家都没有真去填官方那三条限制的坑,而是各自重画了一张表**

| 自建 roster 的样本 | 它真正补的是什么 | 它没补什么 |
|---|---|---|
| `NanmiCoder/dsh-agent-teams` | 事件驱动调度器(idle 边沿原子认领)+ 队长/成员双向邮箱 + 批准后才派工的两段式 + 可选质量门 | 文件隔离(作者明说不做 worktree,只在完成时审计 `changedPaths`);跨进程(锁是进程内 promise 链) |
| `Mlte0907/dsh-teams-x` | 同一套骨架的轻量版:DAG + 磁盘 JSONL 信箱 + 质量门自动派生 repair(上限 3 轮) | 同上;且质量门的 `commandsRun`/`changedPaths` 是成员**自述**,插件不执行 verify 命令 |
| `limuyang2/agent-team` | 成员异构配置(每人独立 provider/model/preset/权限/Skills/MCP) | 依赖图(`dependencyIds` 硬写 `[]`)、租约(`leases` 表存在但无代码)、文件裁决(`fileScopes` 只是文案) |

这三家重画 roster 的真实原因不是「官方 roster 扁平不可变」这一条,而是**官方 roster 的成员不可配置**:官方 `spawn_teammate` 只带 name/description/prompt,不给每个成员单独的模型、预设、权限与技能包。`limuyang2/agent-team` 是最直接的证据——它为了「一个成员一套异构配置」,宁可放弃运行时 spawn/interrupt/wait/DAG,把成员改成**独立根 Agent**而不是子代理。谁要成员异构,谁就得自己造 roster。

### 边界 3 · 跨进程 / 跨机 `[DSH]`

官方给的是**原语，不是产品**：

| 原语 | 它做什么 | 它不做什么 |
|---|---|---|
| `dsh-api-gateway` + `dsh-api-remote-access` | 带类型的 Client↔Host RPC，每次调用**必填 Peer**，非 owner principal 按 role/resource 判定 | 不做传输、不做服务发现 |
| `dsh-acp` | 受信程序用标准 ACP **自动操作持久 agent**：建/恢复会话、选模型、挂 MCP、提交或取消工作 | 不支持删除、fork、transcript 回放、附加目录 |
| `dsh-experimental-worktree` | 从本地提交建**具名分支 + 隔离检出目录**，同一 Session 继续 | 不复制暂存/未暂存/未跟踪/被忽略文件;不提供合并 |

**worktree 的关键细节** `[DSH]`:所有写入仍受现有沙箱约束，创建操作**不会扩大**目标目录或共享 Git 管理目录的写权限。这是边界 3 最重要的一条设计——**隔离不等于放权**。

### 边界 3 的两种流派 `[CAT]`

生态在跨机上分成了方向相反的两种做法：

**A. 镜像流派**——把远端文件当本地文件用。`januory/dsh-remote-workspaces` 明说“不做本地镜像……本地沙箱策略依然生效”；`MingTXin/dsh-remote-workstation` 走 SFTP 挂载，远端 watch 用轮询。共同点是**agent 用同一套工具**，不新增模型工具。

**B. 代理流派**——远端跑完整 agent。`zbzbhs/dsh-remote-agent` 把另一台电脑变成“远程 Agent 同事”：**副机本地跑自己的 DSH 与完整 Agent 循环**，链路断开任务照常继续，模型凭证永不离开那台机器；主机只收回 handoff 摘要与产物清单。`ANetResearch/ANet#dsh-anet` 通过 stdio MCP 接本地 anet 节点，做端到端加密的 A2A 任务与**付费/拒付**。

**B 流派的洞察**:它把“跨机”从**传输问题**降级为**信任问题**。链路断了不会丢工作，因为工作的所有者本来就是副机。代价是副机要独立运行 DSH、独立管凭据。

### 边界 3 的第三形态:接力 `[CAT]`

`IKEASven69/dsh-takeover` 提供 `handoff: 1` 协议：会话卡片**消费即弃**，四态证据账本，补丁随卡走，**用同步盘做跨机接力**，投递失败自动退回复制指令。

这是最朴素也最省事的跨机方案——**没有网络协议,只有文件**。它之所以可行，是因为它把协作状态（卡片 + 账本）做成了**可序列化的自包含单元**。

## 4. 旁支与新分水岭：聊天派生 vs 主动式代理（Superagent）与 Router/Worker 硬分裂

### 4.1 子代理路由不是协作

生态里最大的一坨 `subagent-*`（文件名 49 条）做的其实是**模型路由**:把某个委派任务改写到另一个 provider/model。它们都挂在 `agent/request` 钩子或包装 provider 上 `[CAT]`，例如：

- `Garybot126/dsh-subagent-models`：经 `agent/request` 钩子对每个进程内子代理生效，**不注册设置页、不改 agent preset、不给工具加模型参数**
- `tkaiz0406/dsh-subagent-route-pin`：注册包装 provider，0.2.x 上真正生效的是 `startActivation` 钩子（`0.3.0-rc.4` 改 `continuable: true` 后需复核）

**这一类的价值在杠杆位置，不在协作**:它们证明 `agent/request` 是一条**能在不改任何 preset 的前提下改变委派行为**的缝。属 4 级（policy），不是边界跨越。

### 4.2 聊天内派生子代理 vs 主动式代理（Proactive / Superagent）与结构性工具分裂

Sync 0009（`edb224dca`，16,390 条）中出现了与「当前聊天会话拉子代理」截然不同的第二条协作范式——**外部事件驱动工单**与**结构性角色分裂**：

| 维度 | 聊天内派生子代理（`delegation` / `teams`） | 主动式代理（Proactive / Superagent）与 Router/Worker 硬分裂 |
|---|---|---|
| **谁发起** | 人在当前聊天发消息，由主 Agent 手动调 `subagent` | 外部事件源（GitHub / 飞书 / 微信 / 本地触发）经 `SourceKind` 契约 + Policy/Mandate 准入裁定自动建工单（[`view_proactive_agent`](../../../_digested/view_proactive_agent/README.md)），或由专用 Router 会话分流 |
| **工作单位** | 临时子会话或团队任务行 | 可追踪工单（Ticket / Assignment / Subscription），在独立会话/目录执行，结果回原对话；或 `DSH-taskboard` SQLite 7 态工单（人独享 `done`） |
| **角色防漂移** | 多靠提示词（如 02 的 on-demand）或事后审查 | **结构性工具分裂**：`Jon-Gaara/dsh-agent-orchestrator` 让 Router preset 零执行工具（无文件/shell/skill/job）、Worker 屏蔽路由工具 `[DOC]`；`odai` 用 `tools.guard` 将 child 锁死 8 只读工具并交不可变 SHA-256 证据快照 |
| **原生基座与空缺** | `dsh-subagent` + 已毕业 `dsh-agent-team` | `0.3.0-rc.4` 原生 `dsh-goal`（256 轮续跑）+ `dsh-schedule`（`ctx.schedule.submit` 本地 Source，但忙拒 `SOURCE_TASK_BUSY` 无队列、无工单/Mandate）；`BioAIEvolu/dsh-superagent-ptc` 尝试 preset-first 叠加原生运行时而非整树分叉 `[DOC]` |

## 5. 标杆

**配额**:本卡只深读 **1 个主标杆 + 对照**。其余样本见 [`encyclopedia`](../encyclopedia.md)。

### 主标杆 · 官方 `@deepseek-ai/dsh-agent-team`（`0.3.0-rc.4` 已毕业，非生态条目）

| 必答项 | 内容 |
|---|---|
| **代表什么典型** | 边界 2（同工作区多成员）的**已毕业原生服务**；从 `dsh-experimental-agent-team` 毕业后把成员/消息合流回 `dsh-subagent` 树，却完整保留了定义该边界的三条硬限制 |
| **为什么选它** | 过 **G 已核**:机制读自 `0.3.0-rc.4` 包源码与 README，且清晰给出失效边界——单进程共享 checkout、`writeScopes` 仅警告不阻断、不自动释放 owner |
| **影响力多大** | **它规定了生态的参考基线**:`agent-teams`、`teams-x`、`agent-team`、`DSH-taskboard` 都在跟它的限制划界 |
| **主要特点** | `team/task` v2 完整快照 + `expectedRevision` → `TEAM_TASK_STALE_REVISION`，写后强制 flush（`TEAM_TASK_PERSISTENCE_UNCONFIRMED`），弃历史 `team/member` 与 `team/message/*` 投影 |
| **代价 / 失效** | 文件冲突**无任何裁决**（`writeScopes` 仅 `warnings.add`）；无跨进程与 worktree；任务卡住仍需 Lead 手动回收 |
| **证据级别** | `[SRC-DSH]` `dsh-agent-team@0.3.0-rc.4` `README.md:77,134,140,142,150,194-202`、`lib/index.js:66,163,478` · 状态 `observed` |

### 对照 · 本域其余样本(只给定位,深读见 [03](../encyclopedia.md))

| 样本 | 边界 | 它解决的税 | 一句话 |
|---|---|---|---|
| `NanmiCoder/dsh-agent-teams` | 1+2 | 状态归属 + 失败收敛 | 成员是**可续聊子代理**,权威状态在磁盘 `team.json`,靠 idle 边沿认领任务 |
| `toolclub/dsh-agent-team-gui` | 1+2 | 状态归属 + 成本 | 「默认不派活」写在**提示词**里而不是代码里 |
| `omdsh-dev/dsh_workflow` | 1 | 失败收敛 | 没有 DAG,JS 控制流就是编排;可恢复 = 快照重跑 + 内容键缓存 |
| `limuyang2/agent-team` | 2 | 成员异构 | 成员是**独立根 Agent**,不是子代理 |
| `Mlte0907/dsh-teams-x` | 1+2 | 三笔都试了一遍 | 与官方最要命的三条限制逐条应战,但两条承认未解决 |
| `zbzbhs/dsh-remote-agent` | 3 | 信任 | 把跨机从传输问题降级为信任问题 |
| `Nwflower/dsh-file-claim` | 2 | 冲突裁决 | 唯一真去做**文件写权**裁决的样本 |
| `Chinesezjc/dsh-interconnect` | 3 | 状态归属 | 跨 DSH **实例**的消息总线,无幂等、无离线队列 |
| `IKEASven69/dsh-takeover` | 3 | 冲突裁决 + 收敛 | 没有网络协议,只有文件 |

> 旁支留档(B 级,不立卡):`february2015/dsh-taskswarm`(worktree 补共享 checkout 的空)、`januory/dsh-remote-workspaces`(SSH/SFTP 不镜像)、`ANetResearch/ANet#dsh-anet`(加密 A2A + 限额付费)、`PerryLink/dsh-team-rooms`(跨会话团队房间)、`Noelune/dsh-agent-relay`(HMAC broker 中继)只出现在本节与失败模式表,各有独立卡片供给时再升。

## 6. 体验

**人看到的**:边界 1 是“子代理下拉框”;边界 2 是侧栏里的成员与任务板;边界 3 是**二维码、配对码、设备列表**——跨机协作的第一次体验几乎全是配对流程,不是协作本身。

**模型看到的**:这一层的不对称最值得记。

- 子代理在自己的运行时上下文里收到一条固定声明:**权限范围启动时已固定、需要审批的操作自动拒绝、不要重试被拒操作** `[DSH]`
- 父代理只收到**完成通知**（最终文本 + 可选结构化输出块），看不到子代理的过程
- 团队成员之间的 peer 消息是**user-role 消息**,但两套原语的措辞不同:Agent Teams 用 `Team message from <name>:`,子代理用 `Agent <senderSessionId> sent a message:`(是 id,不是名字) `[DSH]`
- roster 与任务板**不进模型历史，只进日志**;模型对团队的认知来自工具返回值,不来自“看见一支队伍” `[DSH]`

**而消息头不是身份。** 官方把话说得很直:`dsh-tool-subagent-control` 描述「**the service derives that attribution and never treats it as authority**」,`dsh-subagent` 说「**Agent-message authority is exact adjacency**」,Agent Teams 侧同构地写着「Sibling messages never impersonate the Lead through the public adjacent-Agent messaging operation」。也就是说:**agent 之间的身份来自日志里的 `source.senderSessionId` + 相邻性检查,不来自消息文本**。控制面工具连“冒充他人发送”的参数面都不存在——它把确切的活动调用 agent(`exec.agent`)同时作为 sender 与 authority 传入。

**所以“团队”对模型而言是**:我不能扩权、我看不到同伴的过程、我收到的每条同伴消息都长得像用户说话、而且我说我是谁不算数。任何把团队当“共享大脑”的设计，都在这四条上撞墙。

> **`0.3.0-rc.4` 对两处历史事实的重大更新** `[SRC-DSH]`:① 旧版 `0.2.1-rc.3` 中 `dsh-experimental-agent-team-profile` 曾显式禁用四个 subagent 工具，而 **`0.3.0-rc.4` 已彻底废除该互斥 split**——`dsh-base` 同时装载 `dsh-agent-team`、`dsh-tool-agent-team` 与 `dsh-tool-subagent-control`（`cordis.patch.yml:387-415`，仅 `interrupt: false` 默认关），成员统一使用 `send_message` / `list_agents` / `wait_agent`，全树按名（`lead` / `reviewer/checker`）路由；② 子代理服务仍**没有持久的父信箱**，驻留是进程本地的，崩溃可能丢失已接收但未落会话日志的消息（`dsh-subagent/README.md:268-269`）。

## 7. 失败模式

| 失败 | 表现 | 根因 | 谁踩过 |
|---|---|---|---|
| 静默丢消息 | Lead 以为发了,成员没收到 | 官方 Team「无发送重试保证、不去重」 | 官方;`teams-x` 补 60s 投递租约 + release 重试,但仍无 message-id 幂等 |
| 任务永挂 | 成员死了,任务还在 in-progress | 「不会自动释放 owner」 | 官方;`agent-teams` 用 parked 语义**刻意**保留停驻,只给一次冷恢复 |
| 同时改同一文件 | 后写的覆盖先写的,无人察觉 | 共享 checkout + write scope 仅提示 | 除 `file-claim` 外**全员**;`agent-teams` 只在完成时审计 `changedPaths` |
| 深度不够 | 子代理想再雇人,失败 | `maxDepth` 默认 1 | 所有两层 roster |
| 全家卡死 | 一棵树 8 个名额占满,所有新委派被拒 | 容量不排队设计 | `agent-teams`(默认成员 8)/ `team-gui`(成员 32) |
| 跨机断链丢工 | 链路一断整批工作失效 | 镜像流派把工作绑在链路上 | 镜像流派;代理流派不受影响 |
| 配对疲劳 | 每个插件一套扫码/配对/令牌 | 边界 3 没有统一的身份层 | 生态普遍;`remote-agent` 的配对码**不过期、不核验**,只是配置打包串 |
| **假成功** | 任务标 completed,实际什么都没产出 | 完成判据缺项:DSH 的 `kick()` 把 turn 内错误吞掉只走 `agent/error`,判据只看超时与中断 | `remote-agent`(已修,并用源码静态断言钉住三条) |
| **重启归零** | 进程一重启,在跑的团队全标 interrupted,进度清零 | 无执行级检查点 | `team-gui`(明说无自动续跑);`dsh_workflow`(进程重启活跃 run 丢失) |
| **静默失锁** | 租约被接管,原主以为自己还持有 | 无 fencing token,原主 `sync` 时 `mine=[]` 也不报错 | `file-claim` |

## 8. 评估清单

1. 它跨的是哪一道边界?说不出边界的,是不是只是个工具?
2. roster / 任务 / 消息 / 证据分别存在哪里?谁是权威日志——**会话日志,还是它自己写的一份盘上状态**?
3. 它怎么处理官方限制里最要命的那三条(共享 checkout / 单进程 / owner 不释放)——绕过、补上,还是假装不存在?补的那条**有没有留下新的空白**?
4. 成员崩溃、消息丢失、链路断开时,协作状态往哪收敛?收敛靠**心跳、对账器、还是人的手动操作**?
5. 跨机方案里,工作和链路是**绑定**还是**解耦**?断链后还能继续吗?
6. 它有没有把协作状态做成可序列化的自包含单元(卡片/账本/快照)?
7. 模型侧看到了什么?roster 与任务板进了上下文,还是只进了日志?
8. **它的“完成”判据是什么?** 是子代理自述、还是自己有独立证据?自述的判据一定会产生假成功。

## 9. 开放问题

- [ ] `[OPEN]` 官方“单进程共享 checkout”是实验期约束还是立场?若长期成立,worktree 就是团队插件的必需品而非可选。
- [ ] `[OPEN]` 两套 roster（官方 Team vs 自建 team）会不会导致一个会话里出现两个“团队”概念?`limuyang2/agent-team` 与官方包服务键只差一个字母(`agentTeam` vs `agentTeams`),两者可同装,任务板互不相通。
- [ ] `[OPEN]` 边界 3 缺少统一身份层,是否意味着长期只能是“每插件一套配对”?DSH 原生 Peer 模型能否被复用成统一身份?
- [ ] `[OPEN]` 代理流派（副机自主）与镜像流派（本地映射）会长期并存,还是其中一个会赢?
- [ ] `[OPEN]` **磁盘上的 team.json 会不会成为事实上的标准?** 三家自建 roster 都在 `<workspace>/.<plugin>/<teamId>/` 下写自己的状态,彼此不可读。若没有共享 schema,团队状态就无法跨插件迁移。

---

## 证据与边界

> 核对时点 2026-12-19；宿主固定为本机 `@deepseek-ai/dsh@0.3.0-rc.4` 安装树（388 包），名单以 `edb224dca`（16,390 条）为准。下列路径均相对该安装树的 `node_modules/@deepseek-ai/`。

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `maxDepth` 默认 1、`maxActiveSubagents` 默认 8，耗尽抛 `ACTIVATION_LIMIT_REACHED` 不排队 | `[SRC-DSH]` | `dsh-subagent/lib/index.js:1167,2095,3320-3321` | 每棵 activation 树独立计额；显式 depth 可覆盖 |
| `dsh-subagent` 本地/外部分流改按 `provider.continuable === true` | `[SRC-DSH]` | `dsh-subagent/lib/index.js:3387`、`dsh-subagent-spawn-in-process/lib/index.js:27` | 取代 0.2.x 的 `prepareContinuable` |
| `dsh-agent-team` 毕业并与 `dsh-tool-subagent-control` 合流，弃历史 roster/mailbox 投影，保 CAS 与建议性 `writeScopes` | `[SRC-DSH]` | `dsh-agent-team/README.md:77,134,142,150,194-202`、`lib/index.js:66,163,478`、`dsh-base/cordis.patch.yml:387-415` | 新会话默认 `defaultEnabled: false` |
| 子代理驻留进程本地，崩溃可丢未落日志消息，无持久父信箱 | `[SRC-DSH]` | `dsh-subagent/README.md:268-269`、`dsh-tool-subagent-control/README.md:202` | 跨进程需持久邮箱与租约协议 |
| 原生 `dsh-goal`（256 轮续跑）与 `dsh-schedule`（含 `submit` 忙拒不排队）已入默认 bundle | `[SRC-DSH]` | `dsh-goal/README.md:12,46`、`dsh-schedule/README.md:188-228`、`dsh-base`/`dsh-web-app` patch | 无 token 预算、无离线队列/工单审批层 |
| 主动式代理（`SourceKind` 工单）与 `DSH-taskboard`/`odai` 源码机制 | `[SRC-TARGET]` | `_digested/view_proactive_agent/README.md`、`02-dsh-taskboard.md`、`01-odai.md` | `dsh-agent-orchestrator` 与 `dsh-superagent-ptc` 仅核到 registry `[DOC]` |
| 目录检索 259 条 `subagent` / 189 条 `子代理` | `[OBS]` | 2026-10-31 历史快照（Sync 0009 已增至 16,390 条，本表不重算） | 计数随目录增长漂移，不是产品事实 |

**未验证**：外部 provider 的实际中断语义、`dsh-agent-orchestrator` 与 `dsh-superagent-ptc` 的源码实现细节，均标 `[OPEN]`，不作为工程保证引用。
