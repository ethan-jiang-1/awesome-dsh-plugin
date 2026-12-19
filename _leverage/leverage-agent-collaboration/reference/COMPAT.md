---
title: "COMPAT · 兼容性墙：18 张样本在 0.3.0-rc.4 上还剩什么"
domain: agent-collab
kind: guide
positioning: "18 张样本与延伸参照的生命状态与 0.3.0-rc.4 失效点：4 类状态、9 张阻断、逐条证据；回答十问第 10 问。"
read_when: "要引用某个样本前先确认它还成不成立，或判断「机制可学」与「能装」的差别。"
status: living
updated: 2026-12-19
budget: 115
---
# 兼容性墙

> **一句话**：机制可学，不等于能装。本表回答 [`00-map` §4](../00-map.md#4-十个问题全册的验收尺子) 的第 10 问。
> 基线：**`@deepseek-ai/dsh@0.3.0-rc.4`**（388 包，2026-12-19；`dsh-agent-team` 已毕业，`dsh-subagent` 将本地分流键由 `prepareContinuable` 改为 `continuable: true`）；样本版本以各卡页头为准，名单以 `edb224dca`（16,390 条）为准。

## 1. 四种生命状态

| 状态 | 含义 | 处置 |
|---|---|---|
| **active** | 在 npm 且有证据表明可用 | 正常引用；带 `*` 表示 peer 范围未逐卡复核 |
| **unpublished** | 不在 npm，或机制只在源码里 | 可学机制；引用时写明安装来源 |
| **blocked** | 发布物或宿主版本不容 | 只能当机制教材，不能当可安装件 |
| **retired** | 仓库归档/包下架，或宿主已废其关键事件 | 只留教训；不推荐安装 |

## 2. 全表（18/18）

| # | 样本 | 族 | 分级 | 生命状态 | 能装吗 | `0.2.x` / `0.3.0-rc.4` 上的状态与失效点 | 证据 |
|---|---|---|---|---|---|---|---|
| 01 | `agent-teams` | T1 | 典型 | active* | 是（`0.2.x`） | `0.1.30`（`4354b0f`，3,388★ / 72,237/mo）已适配 `0.2.2-rc.2`，Web 路由 503 fail-closed；`0.3.0-rc.4` 去 `prepareContinuable` 后的实装 `[OPEN]` | 卡 01 · `_digested/01` |
| 02 | `team-gui` | T1 | 变体 | **blocked** | 否 | npm 404（仅 GitHub tgz）；**21 个 peer 钉 `>=0.1.5-rc.1 <0.1.6-0`**，且 `toolFilter`/`persona` 在 `0.2.x`/`0.3.0-rc.4` 已换 `agentPreset` | 卡 02 · `_digested/04` |
| 03 | `dsh_workflow` | P1 | 典型 | unpublished | 仅 GitHub（受限） | `@dsh-external/workflow` npm 404；**`0.2.x`/`0.3.0-rc.4` 只读路径因缺 `capabilities.toolFilter` 直接 fail-closed**（仅 `readOnly: false` inline 可绕过）；`main` 停 `0.1.2` | 卡 03 · `_digested/03` |
| 04 | `agent-team` | T2 | 典型 | blocked | 否 | 21 个 peer 均 `^0.1.1-rc.2`，无 `engines.dsh` | 卡 04 L79 |
| 05 | `teams-x` | T1 | 变体 | blocked | 否 | 0.11.5 从未发布；npm 0.2.0 安装缺 `scripts`，且**无跨进程锁**（R5） | 卡 05 · R5 |
| 06 | `remote-agent` | C3 | 典型 | active* | 是 | 未见阻断证据；`0.3.0-rc.4` peer 未逐卡复核 | `crossing/_证据/06` |
| 07 | `file-claim` | X1 | 典型 | active* | 是 | `tools/pre-execute` 在 `0.3.0-rc.4` 仍在；无 epoch 是设计缺口，非兼容问题 | `coordination/_证据/07` |
| 08 | `interconnect` | C2a | 典型 | active | 是 | 源码到 `0.17.0`（`59f8978`，HMAC 配对/`self` 回环/Draft 0.1 联邦草案），**npm 停在 `0.15.0`**（缺 `doctor`/`pair`）；仍无幂等/离线队列 | 卡 08 · `_digested/01` |
| 09 | `takeover` | C1 | 典型 | unpublished | 仅 GitHub | npm 404；tag 指向自述 0.4.2 的树 | 卡 09 §精确坐标 |
| 10 | `expert-mode` | T3 | 典型 | blocked | 否 | 无 preset 声明 + 死目录；`config.persona` 在 `0.3.0-rc.4` 仍抛错（`dsh-tool-subagent/lib/index.js:308`）；缺 `workflow-worker-thread` | 卡 10 L32-38 |
| 11 | `taskswarm` | P2 | 典型 | retired | 否 | npm 全量下架，安装串 404；只能源码装 | 卡 11 §精确坐标 |
| 12 | `eteams` | T1 | 变体 | blocked | 否 | persona 走请求参数仅 0.1.x；`0.2.x`/`0.3.0-rc.4` 无 `startContinuable` | 卡 12 L5 |
| 13 | `agent-relay` | C2b | 典型 | unpublished | 部分 | 0.6–0.8 未发布；npm 0.5.0 没有 wake/长轮询 | 卡 13 L18 |
| 14 | `team-rooms` | C4 | 典型 | retired | 否 | 仓库 archived（2026-10-05）+ npm deprecated；`0.3.0-rc.4` 已知事件表仍不含 `team-room/fact` | `crossing/_证据/14` |
| 15 | `subagent-models` | D1 | 变体 | active* | 是 | `agent/request` 仍在；README 的 preset 优先级与模型校验在实现里不存在 | `delegation/_证据/15` |
| 16 | `route-pin` | D1 | 典型 | active* | 仅源码 | 无 npm；0.2.x 靠 `startActivation` 钩子生效，**`0.3.0-rc.4` 改 `continuable: true` 后包装器与 `agentPreset` 缺口需复核** `[OPEN]` | `delegation/_证据/16` |
| 17 | `fork-lite` | D2 | 典型 | blocked | 否 | **`off-registry`**（`edb224dca` `data/plugins/` 未收录）；peer 全为 0.1.x，5 键 capabilities 与 `0.2.x`/`0.3.0-rc.4` 4 键不匹配 | 卡 17 §精确坐标 |
| 18 | `agent-dag-workflow` | P3 | 典型 | active | 是（npm） | 1.0.1 在 npm；DSH 适配需要 `workflow*` 服务，否则回落内存实现 | 卡 18 · memo 18 |

**统计（18 张样本）**：active 7（其中 5 张 `0.3.0-rc.4` peer/加载未逐卡实测标 `*`）· unpublished 3 · blocked 6 · retired 2。**9 张有阻断性问题**：02/04/05/10/11/12/13/14/17（另 03 只读路径 fail-closed）。

### 2.1 延伸参照系兼容性速览（2026-12-19 @ `edb224dca`）

| 参照对象 | 状态 | `0.2.x` / `0.3.0-rc.4` 兼容要点 |
|---|---|---|
| `shengsheng90/DSH-taskboard` | active（有分发漂移） | 需 Node `>=22.19`/`>=24` `node:sqlite`；19 个 `@deepseek-ai/*` optional peer 写 `*`；源码 `0.1.11` 而 npm 停 `0.1.9`；跨进程缺 `busy_timeout` 0 ms 报 `database is locked` |
| `orziz/odai`（`odai-dsh-plugin`） | active（精确版本敏感） | optional peer 精确钉 `0.2.2-rc.1`；缺 `tools.register(def, { when })` 时条件准入静默退化；窗口比例压缩依赖宿主 `BasicCompactionEngine` 监听器形态 |
| `Proactive / Superagent` D1–D3 | 分裂（未收敛） | 上游 `private: true` 不发 npm；D1 整树分叉背宿主升级税；D2 依赖 `orchestrator.sqlite` 私有表结构，上游改表静默空数据 |
| `dsh-agent-orchestrator` / `dsh-superagent-ptc` | 待实测 `[OPEN]` | 注册表 `edb224dca` 收录；`dsh-superagent-ptc` 声称 preset-first 叠加原生 PTC/Goal/Teams，源码兼容待核 |

## 3. 三条可复用的教训

1. **宿主的事件表与类型面是最脆的依赖。** 14 死于已知事件表不含 `team-room/fact`；17 死于 capabilities 键数；10/12 死于 persona 字段搬迁。**引用样本前先看它 pin 的是哪条宿主线。**
2. **「npm 上有」不等于「装得上」。** 05 的安装脚本没进包、09/03 根本不在 npm。**装不装得上要用发布物验证，不看 README。**
3. **退役样本仍然有价值，但只能当教训。** 11 的 worktree 故障档案、14 的单写链设计，都比它们的可用性更有价值。

## 4. 复核触发

| 触发 | 动作 |
|---|---|
| DSH 基线从 `0.3.0-rc.4` 升到 `0.3.0` 正式版 | 全表重判；重点核对 `active*` 样本对 `continuable: true` 与 `dsh-agent-team` 的适配 |
| 某样本重新发布或复活 | 状态改回 active，重评证据等级 |
| 宿主新增/删除 Team 事件 | 重跑 14 的投影检查 |
| 新样本入册 | 先在本表占一行，再写卡 |

## 证据与边界

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| 9 张有阻断性问题、03 只读 fail-closed、17 `off-registry` | `[SRC-TARGET]`/`[DOC]` | 各卡、`_digested` 源码卡与 `edb224dca` `data/plugins/` | 依赖核对时点 2026-12-19 |
| `team-room/fact` 不在 `0.3.0-rc.4` 已知事件表 | `[SRC-DSH]` | `dsh-session/lib/types/known-event-types.js:21-80` | 未知类型仍可入日志，只是非 surface |
| `*` 的 5 张在 `0.3.0-rc.4` 上未实装验证 | `[OPEN]` | 0.3.0-rc.4 改 `continuable: true`，仅静态核对 | 复核动作：隔离 `DSH_HOME` 实装并查 `dsh plugin list` |
