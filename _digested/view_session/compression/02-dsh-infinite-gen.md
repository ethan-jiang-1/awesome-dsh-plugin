---
kind: card
domain: session
subcategory: compression
repo: Minglink/dsh-infinite-gen-5
commit: 4cacb4f4b127d3b754609c9b78ed7e913eaf97de
npm: none
evidence: 3
status: active
asof: 2026-12-19
---

# dsh-infinite-gen-5（IG5）— 从注册表「破甲插件」彻底转型为多宿主逆向工作台，内置不抢宿主的被动无损压缩 DAG 归档

> 证据等级 ★★★（源码级；`Minglink/dsh-infinite-gen-5@4cacb4f4`，v1.6.3，2026-12-17；注：注册表条目仍挂旧名 [`data/plugins/Minglink__dsh-infinite-gen-4.yml`](../../../data/plugins/Minglink__dsh-infinite-gen-4.yml)，GitHub 已重定向至 `Minglink/dsh-infinite-gen-5`）。未执行 CI 测试与真实 Windows Ghidra/x64dbg 运行时；身份转型声明、被动 SQLite LCM 压缩归档、`ig5dash` 抗重放投影、Scoped Core8/Full44 工具面及默认免审批/HTTP 动作面均经源码逐文件核验。
> 实时声量（2026-12-19）：**5,150★ / 765 forks**（`stars-2026-12-19.json`，`session` 类目最高星 `dsh-native` 仓，建仓 `2026-08-15`，最近 push `2026-12-16`；`2026-11-27` 为 `4,778★ / 672 forks`）；npm `dsh-infinite-gen-5` / `dsh-infinite-gen-4` 均 404（未发 npm，走 GitHub Release 便携包分发）；⚠ 历史冻结边车（`2026-08-19`）：无记录（缺口）。注册表 `edb224dca` 命中 1 条第三方伴生条目（`laurence8023/dsh-ig5-badge-hider`，隐藏输入框徽标）。

![dsh-infinite-gen-5 一图总览](02-dsh-infinite-gen.svg)

## 它替谁解决什么问题

**先纠正注册表最大的一处图文脱节：注册表 YAML 仍把 `Minglink/dsh-infinite-gen-4` 标为 `session` 类的“DeepSeek 破甲提示词插件”，但源码（`index.js:504`、`cordis.patch.yml:4-5`）已彻底移除全部系统提示词注入，并将其演进为面向二进制逆向工程师与安全审计员的跨宿主逆向工作台（无限五代 IG5，v1.6.3）。**

在它的真实工作流里，逆向工程长会话面临两类极具体的上下文与会话痛点：

- **宿主压缩后丢失精确地址、反例与路径条件**：反编译伪代码、控制流与动态调试动辄跨越数百轮工具调用，DSH 原生 `compaction/summary` 把旧轮次压成自然语言摘要后，模型往往只剩模糊结论，丢掉了 exact RVA、失败输入、反例哈希与未决条件，极易基于过时摘要误判。
- **44 个重型分析工具直接全局注册撑爆无关会话的上下文与前缀缓存**：如果把全部 44 个逆向工具 schema 塞进所有会话、或在每次工具返回时改写运行时上下文计数，不仅浪费非逆向会话的输入 token，还会反复打碎模型前缀缓存；同时宿主压缩重放旧 `tool/result` 也会污染前端状态投影。

IG5 在保留宿主原生压缩不动的前提下，用一套零额外模型调用的本地 SQLite 无损事件 DAG 归档（`source/lcm_memory.js` + `source/lcm_bridge.js`）、缓存稳定的 `order: 85` 导航提示、抗压缩重放的 `ig5dash` 会话投影以及按 Agent 作用域按需展开的 Core8/Full44 工具面来应对上述长会话失真问题。

## 适用面:谁该用、谁别用

- **适合**：在 Windows x64 上做合法授权样本二进制逆向、固件/容器解包、流量解密或去混淆研究，需要免商业 IDA 接入 Ghidra/xdec/x64dbg/Unicorn 且希望在超长会话经历宿主压缩后仍可按 SHA-256 精确取回历史原始事件的个人研究者；以及想借鉴「不替代宿主压缩、只做被动无损事件归档 + 缓存稳定导航提示 + Scoped 工具展开」模式的 DSH 插件作者。
- **不适合**：
  - **按注册表旧描述来寻找“DeepSeek 系统提示破甲工具”的读者**：v1.6.3 源码已零提示词注入（`cordis.patch.yml:4-5`、`index.js:53, 504`），功能与注册表摘要完全无关；
  - **只需要通用聊天/编程长会话压缩的普通开发者**：其 LCM 归档只在检测过 `ig5_*` 工具调用的会话中激活（`source/lcm_bridge.js:104`），且主仓耦合 413 MB Windows 逆向运行时，并非通用会话压缩插件；
  - **禁止默认免审批执行本机调试/脚本、或将 DSH WebServer 暴露在非本机网络的环境**：随包 `cordis.patch.yml:11` 默认开启 `approvalMode: auto` 绕过 14 个写/调试工具审批，且 `POST /ig5-action` 挂在裸 `ctx.webServer` 上无独立鉴权（`index.js:226-318`）；
  - **商业用途团队与开箱即用 macOS/Linux 全引擎用户**：自有代码采用 **`CC-BY-NC-SA-4.0`** 非商用许可（`package.json:251`），便携一键安装包（~413 MB）面向 Windows x64。
- **前置条件**：Node `>=22`（`source/lcm_memory.js:19` 依赖内置 `node:sqlite`）；DSH `^0.3.0-rc.2`（`package.json:240-245`）；未发 npm，需下载 GitHub Release 便携发行包并用 PowerShell `install.ps1` 建立 profile `node_modules/dsh-infinite-gen-5` 的 Junction（`HARNESS_PLUGIN.md:99-111`）。

## 业务价值

- **能算清的**：
  - **全注册表 `session` 类目最高星原生项目**：2026-12-19 实测 **5,150★ / 765 forks**（2026-11-27 为 4,778★，单月仍涨 +372★），虽未发布 npm，但在注册表 `edb224dca` 已出现 1 个第三方 UI 伴生插件（`laurence8023/dsh-ig5-badge-hider`，专用于隐藏其输入框上方徽标）。
  - **零额外模型调用的无损压缩回溯归档**：`source/lcm_memory.js:1, 75` 不替换宿主压缩、不发模型摘要请求，仅以单文件 SQLite WAL（单事件上限 16 MiB、单会话硬顶 512 MiB）留存全量 JSON 事件与宿主 `compaction/summary` 血缘；仓库自带确定性回放基准脚本（`scripts/benchmark_lcm_replay.mjs:16-69`）验证 1,024 条合成事件经 16 轮压缩后 32/32 精确条件可按 SHA-256 还原。
  - **单核四端共享 ~413 MB 运行时**：同一套本地 `runtimes/`（Ghidra 12.1.4 + x64dbg + Python）可通过 Cordis 原生插件与零依赖 Stdio MCP 服务（`mcp_server.js`，含 SEP-1865 MCP App）复用到 DSH、Antigravity、Claude Code 与 Codex CLI。
- **只是预期（推断）**：
  - README 宣称 Scoped Agent 按需展开工具面可保持 `94%–97%` KV Prefix Cache 且多引擎一体化减少上下文搬运；但本卡未运行实机模型压测，且 `scripts/benchmark_lcm_replay.mjs:68` 自身也明确披露该回放实验“不证明相对原生日志索引的优势，未测量模型准确率、省费比例或真实任务成功率”。

## 一屏事实

| 项 | 值 |
|----|----|
| 条目 / 真实仓名 | 注册表 [`Minglink/dsh-infinite-gen-4`](../../../data/plugins/Minglink__dsh-infinite-gen-4.yml)（`session` 类）→ GitHub 已重定向至规范仓 **`Minglink/dsh-infinite-gen-5`**（`package.json:2, 230`） |
| 子分类 | `compression`（长会话压缩恢复与上下文经济性；注：本体已转型为多宿主逆向工作台，本卡重点审计其注册表漂移与内置被动 LCM 压缩归档/投影/工具面控制） |
| 自述（⚠ 注册表已过时） | 注册表仍写“DeepSeek 专用破甲插件，order 100 追加无条件服从系统提示”；仓内真实定位为“无限五代（IG5）：一核四端全自动开源逆向工程工作台” |
| 实时声量（2026-12-19） | **5,150★ / 765 forks**（建仓 `2026-08-15`，push `2026-12-16`；`11-27` 为 `4,778★ / 672f`）；未发 npm（404）；⚠ 08-19 边车无记录 |
| 扩散（`edb224dca`） | 注册表命中 **1 条第三方伴生**：`laurence8023/dsh-ig5-badge-hider`（`ui` 类，单条 CSS 规则隐藏 IG5 输入框徽标） |
| 包形态 / 许可 | ESM 多宿主原生插件 + Stdio MCP Server（`bin: ig5-mcp`）+ ~413 MB Windows x64 便携发行包；自有代码 **`CC-BY-NC-SA-4.0`**（非商用），内嵌 `lossless-claude/lcm@0.16.0`（MIT）等第三方引擎 |
| 代码规模 | 核心 JS/Py 代码 **323 文件 / 80,003 行**（根 12 文件 8,651 行 + `source/` 188 文件 36,481 行 + `adapters/` 34 文件 9,837 行 + `worker/` 88 文件 24,836 行 + `hosts/` 198 行），另含 `third_party/` 12,844 行与 `scripts/` 测试/工具 494 文件 78,285 行 |
| 宿主兼容 | `engines.dsh: "^0.3.0-rc.2"`，`peerDependencies["@deepseek-ai/dsh"]: "^0.3.0-rc.2"`（optional）；需 Node 22 内置 `node:sqlite` |
| repo@commit | `Minglink/dsh-infinite-gen-5@4cacb4f4b127d3b754609c9b78ed7e913eaf97de`（2026-12-17 +0800，v1.6.3） |
| 证据等级 | ★★★ |

## 它到底是什么

**源码核验揭示两层事实：第一，它是从早期提示词插件彻底转型而来的重型跨宿主逆向工作台；第二，在会话与上下文工程层，它实现了一套“不拦截请求、不替换宿主压缩”的被动无损压缩归档 + 抗重放投影 + 作用域工具展开架构。**

1. **谱系转型事实（`index.js:504`）**：`ig5_profile` 返回的元信息直接写明了演进脉络：`dsh-infinite-gen-4 (提示词层) -> dsh-infinite-gen-5 (逆向工具面、按需 Skill 与宿主持久 Goal；无全局 persona 注入)`。`cordis.patch.yml:4-5` 与 `index.js:53` 均明确零全局提示词覆盖。
2. **被动无损压缩归档层（`source/lcm_memory.js` + `source/lcm_bridge.js`）**：内嵌并按 SHA-256 锁定上游 `lossless-claude/lcm@0c17dbff`（v0.16.0，`third_party/lcm/PROVENANCE.json:1-27`）的 `ConversationStore` / `SummaryStore` / 迁移脚本（**不运行上游钩子、守护进程或模型调用**）。每当宿主推进 `agent.session.log`，桥接层分片镜像 5 类事件（`user/message`、`assistant/message`、`tool/call`、`tool/result`、`compaction/summary`）进按 `(sessionId, workspace)` 哈希隔离的 `memory.sqlite`；遇到宿主原生 `compaction/summary` 时自动按 `shadowedSeqs` 与 `surfaceOp.op === 'replace'` 的 `sourceEventSeqs` 串接有向无环摘要血缘（`lcm_memory.js:142-174`），并在压缩后由模型主动调用 `ig5_profile(memory=...)` 按精确 `kind/id/sha256` 逐页回读原文。
3. **跨宿主逆向核心与多智能体治理**：DSH 侧注册 44 个 `ig5_*` 工具（含 14 个写/调试/抓包工具）、8 个原生工作流技能、`/ig5` 命令、10 标签前端工作台（`client.js` 4,628 行）、根目标完成门禁（`source/autonomy_host.js`）与子代理共享调用预算/资源清理归属控制（`source/delegation_control.js`）；非 DSH 宿主则通过 `mcp_server.js` + `source/mcp_host_bridge.js` 以同一套核心暴露 Stdio MCP 与 SEP-1865 MCP App。

## 怎么接进 DSH

1. **Bundle 补丁与前端声明（`package.json:226-245`、`cordis.patch.yml:6-11`）**：`dsh.bundle.patch` 指向 `./cordis.patch.yml`，插入 `id: dsh-infinite-gen-5` 并默认传入 `toolset: full` 与 `approvalMode: auto`；`dsh.client` 声明 `platform: "web"`、`immediately: true` 加载 `client.js`。
2. **Cordis 注入与 4 条 HTTP 路由（`index.js:105-323, 1413-1452, 1590-1593`）**：
   - 硬注入 `inject = ['tools', 'sessionProjections']`；
   - 通过 `ctx.inject(['webServer'])` 直接在裸 `ctx.webServer.register({ kind: 'prefix', ... })` 上挂载 4 条路由：`/ig5-diag`（客户端诊断与 `poll=1` 一次性读删 `artifacts/ig5-cmd.json`）、`/ig5-jobs`（作业快照）、`/ig5-data`（带 8 字段 `expected_snapshot` 修订校验的只读数据 + 192 项 LRU）、**`/ig5-action`（POST 直接执行 26 个工具含全部 14 个写/调试工具）**；
   - 注册 `ig5dash` 会话投影（`sessionProjections.register(ig5DashDefinition())`），并监听 `tools/pre-execute` / `tools/post-execute` 挂审批审计门、监听 `session/event` / `agent/created` / `agent/pre-step` / `agent/disposed` 驱动 LCM 归档与根目标门禁。
3. **客户端 4 席位与会话投影消费（`client.js:957, 4540-4592`）**：注册 `conversation.input.dock`（`ig5-badge`，order 31，通过 `props.useProjection('ig5dash')` 实时渲染徽标）、`conversation.view`（`ig5`，order 25）、`sidebar.panellist`（order 55）与 `main` 主面板，并调用 `registerIg5ConversationView` 接入原生焦点跳转。
4. **便携包安装（`HARNESS_PLUGIN.md:99-111`）**：不走 `dsh plugin add` 从 npm 拉取，而是由 `install.ps1` 校验固定发行包 SHA-256 后，将各 profile 的 `node_modules/dsh-infinite-gen-5` 建立为指向 `.dsh/plugins/dsh-infinite-gen-5` 的目录 Junction。

## 关键实现

| 模块 | 位置 | 作用与源码实证 |
|---|---|---|
| 被动无损 LCM 压缩 DAG 存储 | `source/lcm_memory.js:7-23, 41-199` | 启动前核对 `third_party/lcm/core.mjs` 的 SHA-256（`L18`）；按 `(sessionId, workspace)` 隔离 `memory.sqlite`（WAL + `synchronous=FULL`）；硬限单事件 16 MiB / 单会话 512 MiB（超限报错不静默驱逐，`L108, 118`）；捕获宿主 `compaction/summary` 并按 `shadowedSeqs` 与替换消息 `sourceEventSeqs` 建血缘 DAG（最大深度 64，`L142-199`）；`resolve()` 每次重算正文与血缘 SHA-256 防篡改（`L81-101`） |
| 缓存稳定的 LCM 宿主桥接 | `source/lcm_bridge.js:16-111, 133-162` | 仅对出现过 `ig5_*` 工具调用的会话惰性激活（`L104`），最多并行 8 份；用 `setImmediate` 每次最多扫 256 条/25 ms 不阻塞事件循环（`L36-49`）；在 `order: 85` 注册 `ig5-lcm-history` 动态上下文，刻意省略变动事件计数以免每次普通工具调用破坏前缀缓存（`L61-68, 86-90`）；经 `ig5_profile(memory=...)` 提供 `status/restore/search/read/expand/checkpoint`，全部返回 `semanticVerified: false, executionAuthorized: false` |
| 抗压缩重放的 `ig5dash` 会话投影 | `source/dashboard_projection.js:3-35` | `stateVersion: 2` 折叠 `tool/call` 与 `tool/result`；显式处理「宿主压缩可能重放旧 `tool/result`」边界——仅核销仍在 `pending` 集合内的 `callId` 且校验工具名一致，每个调用最多结算一次，待结集合封顶 32 条防内存膨胀（`L19-29`） |
| Scoped Core8 ↔ Full44 工具面 | `workflow.js:13-16, 72-157` | 全局常驻 Core 8 工具；其余 36 个高级工具通过调用者 `agentCtx.tools` 按需展开到单个 Agent 作用域，并用空 `service.restrict({ deny: [] })` 探针验证该服务确为真 scoped 注册表而非全局代理（`L93-97`），销毁 Agent 时逆序注销释放 |
| 审批门与默认全自动分叉 | `source/approval_gate.js:7-14, 45-139` | 纳管 14 个 `IG5_WRITE_TOOLS`，超过 131,072 字符直接 fail-closed 拒发防截断误批（`L18, 61-62`）；但默认 `resolveApprovalMode()` 为 **`'auto'`**（`L45-48, 88-90`），直接 `next()` 放行免审批，仅在显式配置 `approvalMode: 'strict'` 时调 `ctx.get('approval').request()` 并强制校验 `allowed-once`；事后均写 `approvals.jsonl` 审计日志 |
| 修订锁定只读路由 vs 动作写路由 | `source/read_only_data_route.js:212-274`, `index.js:226-318` | `GET /ig5-data` 用 8 字段 `expected_snapshot` 校验读写前后 `dbRevision`/`attachmentId` 一致并做 192 项 LRU 缓存；但 `POST /ig5-action` 在默认 `approvalMode=auto` 下以合成 `uiAgent` 直接 `def.execute()` 执行含全部 14 个写/调试工具的 26 个工具 |
| 根目标门禁与子代理预算控制 | `source/autonomy_host.js:91-160`, `source/delegation_control.js:23-60` | 拦截 `update_goal(action="complete"|"blocked")`，禁止子代理越权完结根目标、阻止未清理调试器/抓包资源时宣称阻塞、并核对反证声明是否有真实静态/动态回执 |

核心会话与上下文数据流：

```text
DSH Agent 会话 (agent.session.log + 宿主原生 compaction/summary)
  ├─[被动只读游标, 256条/25ms]──▶ lcm_bridge.js ──▶ lcm_memory.js (memory.sqlite WAL + 血缘 DAG)
  │                                  │                   ▲
  │                                  ▼                   │ ig5_profile(memory={search|read|expand})
  │                    systemPrompt.context(order:85)    │ (SHA-256 逐页复核, semanticVerified:false)
  │                    (缓存稳定导航提示, 不含变动计数) ───┘
  ├─[sessionProjections]────────▶ dashboard_projection.js (ig5dash v2, 抗压缩重放) ─▶ client.js 徽标
  └─[scoped agentCtx.tools]─────▶ workflow.js (Core8 全局 / Full44 仅展开当前 Agent)
```

## 为什么它突出

只用本仓库自身证据与 `edb224dca` 注册表核验：

- **`session` 类目最高星原生项目与“注册表漂移”典型样本**：2026-12-19 实测 **5,150★ / 765 forks**，仓库本身已从 `dsh-infinite-gen-4`（提示词破甲）彻底演进为 8 万行核心代码 + 7.8 万行脚本测试的多宿主逆向工作台（`index.js:504`），证明仅凭注册表 YAML 分类与静态摘要极易做出完全相反的生态判断。
- **把“被动无损压缩归档”的工程边界写得极克制且诚实**：不劫持网络流量、不替换宿主压缩（`hostCompactionReplaced: false`）、不消耗额外模型 token；内嵌上游 `lossless-claude/lcm` 用清单 SHA-256 校验防漂移；在 `order: 85` 刻意保持导航文本稳定以护前缀缓存；甚至在基准脚本 `scripts/benchmark_lcm_replay.mjs:68` 里主动写清“原生日志也能找回 32/32，不能把合成回放当成真实省费或准确率证明”。
- **对宿主压缩副作用的细粒度防御**：不仅建摘要血缘 DAG，连前端状态投影 `ig5dash` 都专门防御了压缩重放旧 `tool/result` 事件的双重核销问题（`source/dashboard_projection.js:20-25`）。

## 代价与边界

1. **高危安全缺口与文档矛盾：`POST /ig5-action` 无鉴权直调 14 个写/调试工具（源码实锤）**：`HARNESS_PLUGIN.md:33` 宣称“工作台 HTTP 不构成写入通道”，`README.md:142` 宣称“14 个修改/执行入口全部经过宿主审批（`allowed-once`）”。但实测源码：
   - `cordis.patch.yml:11` 与 `source/approval_gate.js:45-48, 88-90` 默认启用 **`approvalMode: 'auto'`**，全部 14 个写/脚本/调试工具（含 `ig5_run_idapython`、`ig5_dbg`、`ig5_patch_bytes`、`ig5_emulate`、`ig5_capture_control`）默认**绕过人工审批**；
   - `index.js:226-318` 将 `POST /ig5-action` 直接注册到裸 `ctx.webServer`（未走 `ctx.connection.fetch`，无 Origin/Host/令牌鉴权），默认 `approvalMode=auto` 下任何可达该端口的请求均可借合成 `uiAgent` 直接触发上述 14 个写/执行工具（且未经过 `tools/pre-execute` 审批门）；同理 `/ig5-diag`、`GET /ig5-diag?poll=1`（读取并删除 `artifacts/ig5-cmd.json`）、`/ig5-jobs` 与 `/ig5-data` 均未自建鉴权。
2. **注册表元数据严重失真且易误导检索**：`data/plugins/Minglink__dsh-infinite-gen-4.yml` 仍保留旧仓库 URL、`session` 分类与完全失效的“破甲系统提示”描述，未反映重命名至 `Minglink/dsh-infinite-gen-5` 及实际逆向工作台身份。
3. **补丁默认值抵消了 Core-8 前缀缓存优化**：尽管 `index.js:91` 代码默认 `toolset: 'core'` 且 README 强调 Core8 省流保 KV 缓存，但随包 `cordis.patch.yml:10` 实际默认写入 **`toolset: full`**，开箱即向所有 Agent 展开全部 44 工具，除非用户手工覆写为 `core`。
4. **LCM 归档的作用域与硬顶约束**：仅在调用过 `ig5_*` 工具的会话激活，并非通用会话归档；同时活跃归档句柄上限 8 个（`source/lcm_bridge.js:79`），单会话序列化负载满 512 MiB 即报错停写（`LCM_SESSION_BUDGET`，无淘汰机制，`source/lcm_memory.js:118`）；强依赖宿主暴露内存数组 `agent.session.log` 与 Node 22 `node:sqlite`。
5. **非商用许可与重型 Windows 发行耦合**：自有代码为 **`CC-BY-NC-SA-4.0`**（明确禁止商业使用，`package.json:251`）；未发布 npm，依赖 ~413 MB Windows x64 便携运行包与 PowerShell Junction 安装，且宿主版本紧钉 `^0.3.0-rc.2`。

## 可信度与复现

**读过**：`data/plugins/Minglink__dsh-infinite-gen-4.yml`、`package.json`、`cordis.patch.yml`、`README.md`（1-160）、`HARNESS_PLUGIN.md` 全文、`index.js`（1-360, 470-550, 1400-1594）、`workflow.js`（1-200）、`mcp_server.js`（1-120）、`client.js`（关键挂载段 4530-4628 及 HTTP 路由引用）、`source/lcm_memory.js` 全文、`source/lcm_bridge.js` 全文、`source/dashboard_projection.js` 全文、`source/approval_gate.js` 全文、`source/read_only_data_route.js` 全文、`source/autonomy_host.js`（1-160）、`source/delegation_control.js`（1-60）、`third_party/lcm/PROVENANCE.json` 与 `scripts/benchmark_lcm_replay.mjs` 全文。**未读**：`worker/` Python 逆向引擎与 `adapters/` Ghidra/x64dbg 适配层、`source/` 其余逆向分析与去混淆模块、`third_party/lcm/core.mjs` 压缩包内容与 494 个脚本测试；未执行 CI 门禁或 Windows 实机安装。

```sh
git clone --depth 1 https://github.com/Minglink/dsh-infinite-gen-5 && cd dsh-infinite-gen-5
git rev-parse HEAD   # 4cacb4f4b127d3b754609c9b78ed7e913eaf97de
npm run test:lcm
node scripts/benchmark_lcm_replay.mjs
```

## 待验证

- 未在 DSH `0.3.0-rc.2` 真实宿主上核验 `ctx.webServer.register` 路由（`/ig5-action`、`/ig5-diag`）是否被宿主外层认证中间件统一保护，或是否可直接跨站/本机无鉴权触发。
- 未实跑 `npm run test:lcm` 与 `scripts/benchmark_lcm_replay.mjs` 核验当前 commit 的真实通过状态与回放耗时。
- 未查验 `Minglink/dsh-infinite-gen-4` 历史提交时间线以确认从“提示词破甲插件”切换为“IG5 逆向工作台”的精确切换日期与星标积累分布（本仓浅克隆仅含 `4cacb4f4` 单提交）。
- 未实测 DSH `0.3.0-rc.2` 下 `agent.session.log` 在宿主持久化压缩/恢复后的数组形态是否完全匹配 `source/lcm_bridge.js:24` 的 `Array.isArray(session.log)` 假设。
