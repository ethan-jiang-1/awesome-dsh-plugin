---
kind: card
domain: proactive_agent
subcategory: contract-extensions
repo: ITC-cloud-soft/biz-ai
commit: aea7744e9ee0c5a1cbe8699fd879e0dd6fea955a
evidence: 3
status: active
asof: 2026-12-19
npm: @dsh-bridge/plugin-superagent-source
---

# superagent-bridge-source — 零上游代码接进 `SourceKind`，让业务系统事件以「待审提案」唤醒 Super-agent

> 证据等级 ★★★（源码级：`ITC-cloud-soft/biz-ai@aea7744e9ee0c5a1cbe8699fd879e0dd6fea955a`，2026-12-18 `v0.3.0`，子目录 `plugins/superagent-source`）。通读插件 `package.json`、`cordis.patch.yml`、`src/{index,kind}.js` 全文、`test/{kind,source,fakes}.mjs`、`example/scenario.mjs`、`scripts/verify-with-superagent.mts`、`README*.md`，以及同仓 `packages/dsh-core/src/{index,runtime,registry,plugin,api-client}.js`。**未**在运行态 DSH 容器中复跑 `dsh plugin add` 或 `verify-with-superagent.mts`。
> 实时声量（2026-12-19）：主仓 **3★ / 3 forks / 6 open issues**（monorepo 仓库级，非本子包独有）；npm `@dsh-bridge/plugin-superagent-source@0.1.0` 近 30 天下载 **429**（2026-11-19~12-18，含镜像/CI）。

![superagent-bridge-source 一图总览](02-biz-ai-bridge-source.svg)

## 它替谁解决什么问题

**角色**：负责把内部业务系统（采购审批、设备点检、工单台账）接入 AI 的平台工程师、业务系统架构师，以及已经在跑 `dsh-superagent`、想把主动唤醒从代码仓扩展到非代码业务事件的团队 lead。

**场景**：采购申请滞留三天、点检逾期或员工在表单里点了「问智能体」，希望 `dsh-superagent` 像收到 GitHub Issue 或飞书消息那样自动评估、建工单、跑分析，并把结果写回那条业务单据本身——同时必须守住两条红线：**AI 只能留待审备注/提案，不能替人审批或改账**；业务人员的 IM 聊天里不被智能体的自由文本刷屏。

**现有笨办法**：要么靠人每天翻后台把滞留单据复制粘贴进 DSH 会话，要么像大多数分叉那样把整个 `dsh-superagent` 源码搬出来硬改渠道（背上整树升级债），或者另起定时脚本调用模型、绕开 `dsh-superagent` 的 Policy 名单、接收表与工单台账。

**为什么现在需要**：上游 `dsh-superagent` 开箱只带 GitHub 和飞书两个 Source，且面向代码仓库；社区此前虽有 `SourceKind` 扩展点文档（`docs/008-cookbook.md`），但外部业务系统的真实落地几乎空白。这个插件用 572 行纯 JS 证明：**不用分叉上游，只消费 `ctx.orchestrator.sources.register` 契约，就能把任意 Bridge v1 业务系统接成第三种 Source**。

## 适用面:谁该用、谁别用

- **适合**：已经在 Linux、macOS 或 WSL 上跑通 `dsh-superagent` 初始部署检查（setup），并且业务系统已实现或计划实现 **Bridge v1** 协议（`GET /bridge/v1/events` + `POST /bridge/v1/proposals`）的企业内部团队；需要「业务系统做唯一事实源、人审提案后才落状态」的强审计流。
- **适合**：正在给 `dsh-superagent` 写第三方 `SourceKind` 插件的作者——它给出了零 import 上游包、鸭子类型 schema、优雅等待 `orchestrator` 服务、以及对接上游真实 `SourceRegistry`/`Engine` 的契约验证脚本样本。
- **不适合**：**没有或不想配置 `dsh-superagent` GitHub setup 的团队**（即使关掉 GitHub Source，上游仍强制过 GitHub 账号与仓库检查，`source.configured()` 之前本插件全程 `paused`）；**原生 Windows 桌面环境**（受上游 POSIX `stateDir` 与 `#!/bin/sh` 垫片所限）。
- **不适合**：期待装完就能让 Executor 直接读写业务数据库的团队（本插件明确**不提供** Executor 业务工具，只把事件 ID 等 4 个环境变量交过去）；也不适合尚未实现 Bridge v1 协议的第三方 SaaS（无开箱即用适配器）。
- **前置条件**：Node `>=22.19`；同 profile 已安装并完成 setup 的 `dsh-superagent`；安装依赖 `peerDependencies: @dsh-bridge/dsh-core ^0.2.0`；业务系统支持服务令牌访问 `GET /bridge/v1/events`（如需回复，还须声明 `agent_note` 等提案类型并对重复 `messageId` 返回 HTTP `409`）；必须手动在 superagent 的 **Settings → Prompts** 中改写 `scope` 段，否则默认代码仓提示词会忽略所有业务事件。

## 业务价值

**能算清的**

- **零分叉侵入面**：核心源码仅 **2 个文件 / 572 行 JS**（`src/index.js` 200 行 + `src/kind.js` 372 行），零 import `dsh-superagent`、零 `@deepseek-ai/*` 依赖、不注册 HTTP 路由、不接管 IM 聊天。
- **写边界与凭据隔离可核验**：全插件唯一写请求是 `POST /bridge/v1/proposals`（`src/kind.js:336,362-364`），无任何 approve/reject/decide/pay 调用；注入给 Executor 的环境变量严格限定为 `DSH_SUPERAGENT_BRIDGE_{SYSTEM,EVENT_ID,EVENT_TYPE,SUBJECT}` 4 个非凭据字段（`src/kind.js:313-330`）。
- **测试与契约覆盖**：含 **615 行**单元测试（`kind`/`source`/`example`/`fakes`）+ **104 行**直接针对上游真实 `SourceRegistry`/`Engine`/`Store`/`settingsPolicy` 的验证脚本（`scripts/verify-with-superagent.mts`）。
- **声量与生态信号（量纲分开）**：主仓 `ITC-cloud-soft/biz-ai` **3★ / 3 forks / 6 open issues**（2026-12-19 实测，属整个 Bridge 框架 monorepo，非本子包独有）；npm `@dsh-bridge/plugin-superagent-source@0.1.0`（2026-12-03 发布）近 30 天下载 **429**（2026-11-19~12-18，含镜像/CI）；它使注册表里第三方 D2 `SourceKind` 扩展数量翻倍（1→2），是外部 `SourceKind` 契约复用的首个业务系统级样本。

**只是预期（推断，无实测数据）**

- 把逾期单据发现与初审备注纳入 `dsh-superagent` 自动化流水线，推断可减少人工巡检与复制粘贴，但缺少真实生产企业采用量、审核耗时或误报率数据；本卡不给 ROI。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 / 类目 | `ITC-cloud-soft/biz-ai#superagent-source` / **workflow**（[registry](../../../data/plugins/ITC-cloud-soft__biz-ai--plugins-superagent-source.yml)） |
| 层 | **D2 contract-extensions**：零上游代码、零 `@deepseek-ai/*` 依赖，通过 `ctx.orchestrator.sources.register` 注册 `bridge` Source |
| 自述 | 为 `dsh-superagent` 新增 `bridge` Source kind：实现 Bridge v1 协议的业务系统像 GitHub/飞书那样唤醒 agent，回复作为待审提案写回业务对象；不注册 HTTP 路由 |
| 声量 | 主仓 **3★ / 3 forks / 6 open issues**（GitHub API，2026-12-19 实测；仓库创建 2026-11-13，最近 push 2026-12-18；**仓库级，属 `biz-ai` monorepo**） |
| 包形态 / 许可 | npm `@dsh-bridge/plugin-superagent-source@0.1.0`（2026-12-03 发布，历史版本 `0.0.0-stage`、`0.1.0`）、**Apache-2.0**；`dsh.bundle.patch` → `cordis.patch.yml` |
| 下载 | npm 近 30 天 **429**（2026-11-19~12-18，`api.npmjs.org`；**含镜像/CI，不等于企业装机数**） |
| 宿主与依赖 | `engines.node >=22.19`；`peerDependencies`: `@dsh-bridge/dsh-core ^0.2.0`；无 `engines.dsh`、无 `@deepseek-ai/*` 依赖、不依赖 `vendor/dsh-im` |
| 代码规模 | `src/` **2 文件 / 572 行** JS（`index.js` 200 + `kind.js` 372）；`test/` 4 文件 615 行；`scripts/verify-with-superagent.mts` 104 行；`example/` 2 文件 90 行；合计 **1,381 行** |
| 契约面 | 消费上游 `ctx.orchestrator`（`sources.register` / `context` / `ready` / `configured` / `config` / `receive` / `state` / `threads.describe` / `report`）+ `ctx.bridgeApps` + Bridge v1（`GET /bridge/v1/events`、`POST /bridge/v1/proposals`） |
| repo@commit | `ITC-cloud-soft/biz-ai@aea7744e9ee0c5a1cbe8699fd879e0dd6fea955a`（2026-12-18 `v0.3.0`，目录 `plugins/superagent-source`） |
| 证据等级 | ★★★ |

## 它到底是什么

**一句话：它是一个纯 JS 翻译层，把「Bridge v1 业务事件流 → 待审提案」完整映射到 `dsh-superagent` 的 `SourceKind` 运行契约上，不改上游一行代码。**

它的核心设计是把 `dsh-superagent` 的 7 个领域概念一对一落到业务系统对象上（`src/kind.js:4-9`、`README.zh-CN.md:27-37`）：

| `dsh-superagent` 概念 | `bridge` Source 的落点 | 源码锚点 |
|---|---|---|
| Source kind | 单一种类 `bridge`；每个业务系统是配置表 `systems[]` 中的一行 | `src/kind.js:15,86-103` |
| Trigger | `GET /bridge/v1/events` 的单条事件；`id = sha256(JSON.stringify(['bridge', system, String(event.id)])).slice(0, 32)`，与上游 `key()` 同构以便重放去重 | `src/kind.js:32-34,195` |
| Thread | 业务对象本身：`<system>:<aggregateType>:<aggregateId>`（外部展示带 `bridge:` 前缀） | `src/kind.js:148,197,204` |
| Actor | payload 中首个命中 `actor` 键清单（默认 `['actorUserId']`）的不透明用户 ID，拼为 `<system>:<userId>`；无行动者的系统事件（如定时扫描）设 `human: false`、空 actor，由接收表按 CI 类非人来源裁定 | `src/kind.js:20,162-169,198-200` |
| `addressed` | 事件 `type` 命中该行 `addressed` 白名单时标 `'direct'`，进入显式请求判断 | `src/kind.js:182,201` |
| `scope` | 未列出的系统返回 `system_not_listed`；manifest 标 `internal` 的框架内部事件（审批卡、聊天绑定）返回 `internal_event` 记为 `filtered` | `src/kind.js:272-278` |
| Channel（写回） | 向业务对象发 `POST /bridge/v1/proposals`（默认 `kind: 'agent_note'`），落为 `pending_review` 待人审核，**从不发 IM 自由文本** | `src/kind.js:19,279-287,346-372` |

一个精巧的解耦细节：**全仓零 import `dsh-superagent`，也不依赖 `zod`**。上游 `SourceRegistry` 校验 `kind.schema` 和 `kind.policy.schema` 时只调用 `.parse()` / `.safeParse()`，本插件直接手写 12 行 `schemaOf(parse)` 鸭子类型封装（`src/kind.js:38-49`）配合 `strictObject`/`integer`/`oneOf`/`list` 校验器（`:51-76`），彻底摆脱上游包路径与 zod 版本绑定。

## 怎么接进 DSH

1. **最小 Bundle 清单**：`package.json:41-45` 声明 `"dsh": { "bundle": { "patch": "./cordis.patch.yml" } }`；`cordis.patch.yml:6-8` 只做一条 `insert`（`id: superagent-bridge-source`，`name: '@dsh-bridge/plugin-superagent-source'`），无默认配置、无前端 client 模块、不注册 HTTP 路由。
2. **故意不写静态 `inject`**：`src/index.js:13` 显式导出 `export const inject = []`，而把等待 `orchestrator` 推迟到 `apply()` 内部通过 `whenServices(ctx, ['orchestrator'], ...)` 响应式挂载（`src/index.js:54-58`，实现见 `packages/dsh-core/src/runtime.js:40-52`）。这样在未安装 `dsh-superagent` 的 profile 里插件不会卡死加载，而是等待 `config.notice`（默认 30 秒）后输出一条明确 info 日志并保持空闲（`src/index.js:43-52`）；timer 调用了 `.unref?.()` 不阻塞进程退出（`:50`），`ctx.effect` 负责卸载清理（`:52`）。
3. **双层应用登记与令牌留存**：通过 `watchRegistry(ctx, () => own() ?? null)`（`src/index.js:29-41`，实现见 `packages/dsh-core/src/index.js:75-85`）优先读取同 profile 的 `ctx.bridgeApps` 服务（`bridge-apps` 插件）；若不存在或为空，回退到本插件 `cordis.patch.yml` 中的 `config.applications`（格式 `{ id, apiUrl, serviceTokenEnv, manifestUrl }`）。服务令牌按次动态读取环境变量（`packages/dsh-core/src/registry.js:173-174`），只停留在 DSH 宿主进程内，不进入 superagent 的设置库。
4. **面板自动呈现，无自建前端**：`createBridgeKind` 声明的 `fields`（`src/kind.js:249-270`）、`policy.fields` 与 `policy.rows`（`:294-312`）均带中英双语标签，挂上 `orchestrator` 后直接由 `dsh-superagent` 原生面板渲染到 **Sources → 业务系统（Bridge v1）** 与 **Eval → On each Source**。
5. **非代码场景必改提示词**：superagent 默认 prompt 假设处理代码仓请求；作者实测表明若不在 **Settings → Prompts** 的 `scope` 段显式纳入 `bridge` 业务事件，主 Session 会把甚至 explicit 的业务事件判 `ignore`（`README.zh-CN.md:82-92,169`）。

## 关键实现

| 文件 | 行数 | 作用 | 关键锚点 |
|---|---:|---|---|
| `plugins/superagent-source/src/index.js` | 200 | 插件入口、`whenServices` 挂载、轮询主循环、分页游标与健康上报 | `:13` 空 `inject`; `:43-58` 缺服务提示与挂载; `:65-86` `attach`; `:89-116` `watch`; `:127-180` `pollRound`/`pollSystem` |
| `plugins/superagent-source/src/kind.js` | 372 | `bridge` `SourceKind` 完整实现：手写 schema、事件翻译、scope/policy/env 与提案写回 | `:32-34` `key`; `:38-49` `schemaOf`; `:85-130` 两套 Schema; `:151-211` 校验与 `bridgeTrigger`; `:240-332` `createBridgeKind`; `:346-372` `sendProposal` |
| `plugins/superagent-source/cordis.patch.yml` | 8 | 单条 bundle insert 声明 | `:6-8` |
| `plugins/superagent-source/scripts/verify-with-superagent.mts` | 104 | 对接上游真实 `SourceRegistry`/`Engine`/`Store`/`settingsPolicy` 的契约验证脚本 | `:16-23` 动态 import 上游源码; `:43-63` 真注册表验证; `:65-101` 轮询/重放/写回/注销全链路 |
| `plugins/superagent-source/test/{kind,source,example,fakes}.mjs` | 615 | 单元测试与假 `SourceHost` / 假 Bridge v1 服务 | `kind.test.mjs:11-155`; `source.test.mjs:24-228` |
| `packages/dsh-core/src/{index,runtime,registry,api-client}.js` | 888 | 共享底座：`watchRegistry`、`whenServices`、应用登记、`createBusinessApi` | `index.js:75-85`; `runtime.js:40-52`; `registry.js:171-187`; `api-client.js:132-208` |

**数据流（入站拉取 + 提案回写）**：

```text
1) 入站轮询（src/index.js:89-180）
   watch() → await source.ready → source.configured() ?
     ├─ false → source.report('bridge', paused/setupPending) 并退出
     └─ true  → 每 pollSeconds(默认30s) 调 pollRound()
                  └─ 逐系统 pollSystem()（最多 MAX_PAGES_PER_ROUND=10 页）
                       ├─ 读游标 source.state.get('bridge-cursor:<system>') ?? 0
                       ├─ GET /bridge/v1/events?after=&limit=（api-client 注 x-service-token + traceparent + 验 bridge-protocol:1）
                       ├─ validEvent() 筛掉坏信封(计数 unreadable)，跳过 event.id <= after
                       ├─ eventInfo(manifest) 补标签/链接/internal → bridgeTrigger() 生成 Trigger
                       ├─ await source.receive(trigger) → source.threads.describe(threadKey, ...)
                       └─ 整页收完后才写游标 Math.max(after, body.nextAfter)（永不后退）

2) 准入与执行（dsh-superagent 侧 + src/kind.js:272-330）
   scope() 过滤 unlisted/internal_event → Policy(allowed: <sys>:<uid>) + 接收表(listen: all|addressed)
   → 建 Ticket → Executor 仅获 4 个非凭据环境变量 DSH_SUPERAGENT_BRIDGE_{SYSTEM,EVENT_ID,EVENT_TYPE,SUBJECT}

3) 提案写回（src/kind.js:279-287, 346-372）
   channel.allowed(reply==='proposal' && 系统仍在列) → sendProposal()
   → 截断至 MAX_REPLY_CHARS=4000 → POST /bridge/v1/proposals { kind: replyKind, payload: { ..., messageId } }
   → 2xx / 409(重复 messageId 幂等) → 'sent'
   → 404 / 410 / 422(对象已删/关闭) → 'gone'
   → 其它错误(401/403/5xx/断网) → 抛错交上游 Outbox 退避重试
```

**容错与生命周期细节**：

- **防未捕获拒绝杀进程**：`attach()` 显式在 `watch(...).catch(...)` 里把逃逸异常转成 `source.report('bridge', { state: 'error', ... })`（`src/index.js:78-80`），注释点明 DSH 进程会因 unhandled rejection 退出。
- **游标原子语义**：只有当前页全部 Trigger 都经过 `await source.receive(...)` 后才更新 `bridge-cursor:<system>`；中途报错或 `AbortSignal` 中断则游标不动，下次重读依赖 `sha256` 稳定 `trigger.id` 自动判定为 `duplicate`（`src/index.js:161-177`、`test/source.test.mjs:68-83`）。
- **多系统失败隔离**：`pollRound()` 遍历每个系统各自 `try/catch`，单个系统失联或 401 不阻断同轮其它系统的拉取，全部试完后再汇总抛错计入 `failuresBeforeError`（默认 3 次，单次失败不标红）（`src/index.js:104-112,127-144`）。
- **重复注册不崩溃**：`host.sources.register(kind)` 若因同名 `bridge` 已存在而抛错，`attach()` 捕获记录错误日志并返回空 disposer（`src/index.js:69-74`）。

## 为什么它突出

只用本插件与同仓自身证据：

- **首次验证了「外部业务系统纯走 `SourceKind` 契约扩展 `dsh-superagent`」的可行性**：不复制上游源码、不依赖任何 `@deepseek-ai/*` 包，用 572 行 JS 和自写 `schemaOf` 完整接入 `SourceRegistry` 的配置、表单、健康板、Policy、接收表、Channel 与 Executor 环境变量七个扩展点。
- **把业务审计约束写死在传输协议与返回码里**：唯一写端点是 `POST /bridge/v1/proposals`（待审态），用 `messageId` + `409 → 'sent'` 承接上游 Outbox 至少一次投递的幂等性，用 `404/410/422 → 'gone'` 精准终止失效对象的无效重试，并严格把服务令牌挡在 Executor 环境变量之外。
- **契约自证深度远超一般小星仓**：除了 615 行 mock 单测和内存业务示例，仓库自带 `scripts/verify-with-superagent.mts` 直接加载上游真实源码跑注册、入站、Policy 闸门、重放去重与写回验证；README 还诚实披露了 2026-12-02 真实容器联调中暴露的两个结构性坑（默认代码仓 prompt 忽略业务事件、以及 worker 无令牌却翻读了 `cordis.patch.yml`）。

## 代价与边界

1. **无版本化的运行时事实契约**：零 import 上游换来了零依赖冲突，但也失去了编译期与安装期类型检查。插件强依赖 `ctx.orchestrator` 的 9 个方法/属性形状、`SourceKind` 对象契约（含 `fields` 表单描述与 `policy.rows` 单元格名 `listedUnaddressed`/`unlistedAddressed`/`unlistedUnaddressed`），甚至手工复刻了上游 `key()` 的 `sha256(JSON.stringify(values)).slice(0, 32)`（`src/kind.js:32-34,309`）。上游任一字段改名，本插件只会在运行期注册失败记一条日志或静默行为偏移。
2. **Worker OS 级完全权限仍是硬边界（作者实测暴露）**：`environment.values` 确实不传服务令牌（`src/kind.js:313-330`），但上游 worker 以操作者 OS 用户、`danger-full-access` 执行。作者 2026-12-02 实测中，worker 在没有令牌的情况下依然读取了 profile 的 `cordis.patch.yml`、superagent 存储和本插件源码并直接调用了业务系统（`README.zh-CN.md:97-99`）。因此绝不可把 `serviceToken` 明文写进配置或任何该用户可读文件，且必须用独立 OS 账号运行 superagent。
3. **继承上游 POSIX 与 GitHub setup 门槛**：即使完全不用 GitHub，`dsh-superagent` 的 setup 仍强制要求 GitHub 仓库与账号（否则 `source.configured()` 为 `false`，本插件退出轮询停在 `setupPending`，`src/index.js:92`），且仅支持 Linux/macOS/WSL。
4. **能力刻意留白，开箱需要二次配置**：不含 Executor 业务读写工具（只传 `DSH_SUPERAGENT_BRIDGE_EVENT_ID` 供后续按事件委托使用）；未实现 `threadContext`（Bridge v1 无历史读取接口，评估只能看当前单条 Trigger 文本，`README.zh-CN.md:188-189`）；必须手动改写 superagent 的 `scope` prompt；且 `explicit` 请求会产生两条 `agent_note`（先一条 `acknowledgement` 确认，再一条 `reply` 回复，审单人需手动处理确认备注，`README.zh-CN.md:94-95`）。
5. **拉取吞吐与截断边界**：单系统每轮最多读 `MAX_PAGES_PER_ROUND = 10` 页（默认 1,000 条，`src/index.js:17,156`），突发事件积压需跨多个 `pollSeconds` 周期追平；`failuresBeforeError` 默认 3 轮连续失败才报 `error`（`:106`），偶发 1–2 次故障保持静默；回复超 `MAX_REPLY_CHARS = 4000` 字会被静默截断加 `…`（`src/kind.js:22,360`）。
6. **绑定 Bridge v1 生态与 `@dsh-bridge/dsh-core`**：仅服务实现了 Bridge v1 协议的业务系统；发布包声明 `peerDependencies: @dsh-bridge/dsh-core ^0.2.0`（`package.json:49-51`），安装时需确保该 peer 可解析。

## 可信度与复现

- **读过**：`data/plugins/ITC-cloud-soft__biz-ai--plugins-superagent-source.yml`；`plugins/superagent-source/` 下的 `package.json`、`cordis.patch.yml`、`src/index.js`、`src/kind.js`、`test/{kind,source,fakes}.mjs`、`example/scenario.mjs`、`scripts/verify-with-superagent.mts`、`README.md`、`README.zh-CN.md` 全文；以及同仓 `packages/dsh-core/src/{index,runtime,registry,plugin,api-client}.js`。
- **实时查询（2026-12-19）**：GitHub API `ITC-cloud-soft/biz-ai`（3★ / 3 forks / 6 issues / Apache-2.0 / pushed `2026-12-18`）；npm registry `@dsh-bridge/plugin-superagent-source`（`0.1.0`，发布于 `2026-12-03`）及 `api.npmjs.org` 月下载 `429`（`2026-11-19~12-18`）。
- **未做**：本机浅克隆未执行 `pnpm install`（裸跑 `node --test` 因工作区依赖 `@dsh-bridge/dsh-core` 未链接而报 `ERR_MODULE_NOT_FOUND`）；未实跑 `verify-with-superagent.mts`；未在真实 DSH + `dsh-superagent` 容器里复现 2026-12-02 联调步骤（联调结果均明确标为作者 README 记录）。

```sh
git clone --depth 1 https://github.com/ITC-cloud-soft/biz-ai && cd biz-ai
git rev-parse HEAD   # aea7744e9ee0c5a1cbe8699fd879e0dd6fea955a (v0.3.0)
wc -l plugins/superagent-source/src/*.js                                # 200 + 372 = 572
grep -rn 'dsh-superagent\|@deepseek-ai' plugins/superagent-source/src/  # 仅注释，0 import
pnpm install && pnpm --filter @dsh-bridge/plugin-superagent-source test
curl -s https://registry.npmjs.org/%40dsh-bridge%2Fplugin-superagent-source
curl -s https://api.npmjs.org/downloads/point/last-month/%40dsh-bridge%2Fplugin-superagent-source
```

## 待验证

1. **脱离 monorepo 的独立 npm 安装链路**：`package.json` 声明 `peerDependencies: @dsh-bridge/dsh-core ^0.2.0` 且 `README` 演示的是 `link:$PWD/plugins/superagent-source`；用户直接执行 `dsh plugin --profile superagent add @dsh-bridge/plugin-superagent-source` 时，`@dsh-bridge/dsh-core` 在 npm 上的版本匹配与加载行为未实测。
2. **真宿主复跑契约脚本**：未实际 clone `dsh-superagent-prototype@8c32a9dc` 并运行 `scripts/verify-with-superagent.mts`，也未在 `0.2.2+`/`0.3.0` 新版 DSH 宿主上复现完整收发链路。
3. **`listen: all` + `inferred` + 多业务系统并发路径**：作者 README 自身也列明该路径、`failuresBeforeError` 连续失败切 `error` 以及接入第二个业务系统均尚未在真实运行中的 DSH 验证（`README.zh-CN.md:176-177`）。
4. **上游协议演化后的失败形态**：若上游更改 `SourceKind` 字段或 `key()` 算法，本插件在运行态的具体降级表现（静默丢事件还是面板白屏）尚缺负向回归测试。
