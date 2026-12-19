---
kind: card
domain: model
subcategory: routing-gateway
repo: Alice-Marx/dsh-model-router
commit: 141d2ca5bd80497298f7e8777cdb8c8640e75084
evidence: 3
status: active
asof: 2026-12-19
npm: @ljwei-stak/dsh-model-route-bot
---

# dsh-model-router — 双形态任务路由工作台：确定性 DAG 求解、预算预占锁与 15 款官方 CLI 托管（完整版内嵌 DS-Bot）

> 证据等级：★★★（源码级；`Alice-Marx/dsh-model-router@141d2ca5bd80497298f7e8777cdb8c8640e75084`，2026-12-18，v0.87.2）。
> 数据截止 `edb224dca`（2026-12-19）。星标 **1,038★ / 39 forks**（2026-12-19 全量星标快照实测，建仓于 `2026-09-01`，`2026-08-19` 历史边车未覆盖记 `—`）；同仓发布两个 npm 包：完整 Bot 版 `@ljwei-stak/dsh-model-route-bot` 与纯路由版 `@ljwei-stak/dsh-model-router`（实时月下载待 `live_probe.py` 补采）。

![dsh-model-router 一图总览](01-dsh-model-router.svg)

## 它替谁解决什么问题

同时拥有多家正规模型 API（如 DeepSeek、Claude、GPT、Gemini、Qwen）和多个厂商官方 CLI（Claude Code、Codex、Gemini CLI、Qwen Code、CodeBuddy Code 等）的开发者与小团队，面对复杂任务时常遇到三个笨办法：一是全程硬扛最贵模型，月底才发现账单失控；二是手工把任务拆成调研、编码、复核三段，分别切模型或开终端粘贴上下文；三是让多个并行会话同时跑 API 调用，没有跨进程预算闸门，也没有写文件前的干净 Git 隔离与费用预览。

`Alice-Marx/dsh-model-router` 用同一代码仓给出两档解法：**纯路由版**（`@ljwei-stak/dsh-model-router`）在 DSH 已有模型目录之上提供可审查的 DAG 任务拆包、确定性成本/质量分配求解、带文件锁的日/月预算预占与 15 款官方 CLI 的沙箱/独立工作树执行；**完整 Bot 版**（`@ljwei-stak/dsh-model-route-bot`）进一步把这套路由器、内嵌的 DS-Bot 多 Bot 群聊工作区、独立 AI/ChatGPT 订阅连接以及局域网 Windows 远程电脑控制合进同一工作区。

## 适用面：谁该用、谁别用

**适合**：已配置好正规 API Key 或厂商官方 CLI、希望在执行前看到“模型/工具 + 权限边界 + 预估 USD 费用”确认单再落盘执行的技术用户；需要按日/月 API 限额做硬暂停且区分订阅与 API 计费的个人或小团队；想把多模型路由升级为持久化多 Bot 协作与自有 Windows 电脑远程托管的高阶玩家（选完整版）。

**不适合**：指望“装完在普通聊天框里对单条请求无感做首 token 前代理故障切换”的用户——**纯路由版根本不注册 `ctx.llm` 代理 provider**，它通过显式工作台和 `model_router_*` 工具运作；不适合不想随 DSH 每个小 rc 版本频繁升级插件的用户（其 `peerDependencies` 逐条列举精确 rc 版本，新 rc 一出即需跟版）；也不适合禁止安装原生依赖（`better-sqlite3`、可选 `@lydell/node-pty`/`playwright`）或禁止完整版改动宿主 `web` 搜索配置的受限环境。

**前置条件**：Node `>=22.19`；DSH 宿主版本必须命中精确白名单（`0.2.0-rc.1` 至 `0.3.0-rc.4` 的 13 个指定版本，`package.json:379`）；同一 profile 只能在完整版与纯路由版中二选一（共用 Cordis ID `model-router-galgame` 与状态目录 `~/.dsh/model-router/`）；需要修改代码时目标仓库必须是干净的 Git 仓库；估算准确 USD 费用需用户先在配置里填写真实路线单价。

## 业务价值

**能算清的**：预览计划、比较省钱/均衡/效果三档方案与生成工作包均在本地确定性执行，**确认前发起 0 次模型调用**；预算预占锁（`budget-reservations.mjs`）把多宿主进程并发超支风险收口到单一 `state.json.lock` 事务，并把订阅次数与 API 金额分账核算；15 款官方 CLI 纳入封闭注册表，免去为每款工具手写安装与探测脚本，失败步骤可按 `runId + packageId` 局部重跑而不重做已完成工作包（`model_router_rerun_step`）。

**只是预期**（推断，无实测统计）：多模型 DAG 拆分相对于单一大模型的实际省钱比例、启发式任务分类与 LiveBench 评分映射在真实复杂工程任务上的准确率、以及完整版多 Bot 分工与远程桌面在长期运维中的可靠性——本卡未做端到端任务基准评测。

## 一屏事实

| 项 | 值 |
|---|---|
| 条目 | `Alice-Marx/dsh-model-router`（[registry](../../../data/plugins/Alice-Marx__dsh-model-router.yml)），`model` 类 |
| 自述 | 「为 DeepSeek Harness 规划有依赖的工作包，将其分配给已配置的模型 API 或支持的厂商 CLI，并提供费用预览」 |
| 星标 | **1,038★ / 39 forks**（2026-12-19 全量星标快照实测，建仓 `2026-09-01`；⚠ 2026-08-19 边车未覆盖记 `—`） |
| 双包形态 | 完整版 `@ljwei-stak/dsh-model-route-bot`（根 `package.json`：`cordis.patch.yml` 插 `model-router-galgame` + `web-search-auto` 并改写 `web` 配置）；纯路由版 `@ljwei-stak/dsh-model-router`（`packages/model-router-plugin/`：仅插 `model-router-galgame`） |
| 版本与许可 | `v0.87.2`（MIT；内嵌 `modules/bot-runtime/vendor/ds-bot` v0.2.7 源自 `Fei2411/DS-Bot` Apache-2.0） |
| 代码规模 | 非测试源码约 **21.3 万行**（`.dsh-plugin/` 26,911 + `packages/orchestration/` 29,278 + `packages/{bot-engines,capability-broker,cli-runtime}/` 6,068 + `apps/integration-client/` 10,229 + `modules/bot-runtime/` 含 vendored `ds-bot` 137,617 + `remote-computer-agent/src/` 3,122），外加 `tests/` 272 文件 **42,126 行** |
| 宿主兼容 | `engines.node >=22.19`；9 个 `@deepseek-ai/*` peerDeps 精确枚举至 `0.3.0-rc.4`；依赖 `better-sqlite3`、`@earendil-works/pi-ai`、`@modelcontextprotocol/server`、`ws`、`jose` 及可选 `@lydell/node-pty`/`playwright` |
| 仓库 commit | `141d2ca5bd80497298f7e8777cdb8c8640e75084`（2026-12-18，`Release 0.87.2 with DeepSeek Harness 0.3.0-rc.4 support`） |

## 它到底是什么

**源码证实，这个仓库名虽叫 `dsh-model-router`，但已按同一内核分叉出“纯路由控制面”与“完整 Bot 操作系统”两层产品——而且它的路由核心并不是透明代理，而是显式的“规划 → 求解 → 审批 → 预算预占 → 执行收据”工作台。**

- **路由内核层**（`.dsh-plugin/router-core.mjs` + `.dsh-plugin/shared/`，约 2.69 万行）：纯路由包 `@ljwei-stak/dsh-model-router` 的入口 `.dsh-plugin/router-only.mjs` 仅重导出 `router-core.mjs`（2 行）。它**不注册任何 `ctx.llm` 适配器**，而是只读发现 DSH 已配置的模型目录，在工具层和工作台提供任务难度评估、DAG 工作包组合优化、官方 CLI 探测/安装/受控运行与带文件锁的费用账本。
- **完整 Bot 扩展层**（`.dsh-plugin/index.mjs` + `.dsh-plugin/bot-product.mjs` + `packages/orchestration/` + `modules/bot-runtime/` + `remote-computer-agent/`，约 18.6 万行）：在内核之上嵌入 `Fei2411/DS-Bot` v0.2.7（Apache-2.0，附产品 overlay），才开始真正调用 `ctx.llm.registerAdapter`（挂载独立 BYOK 提供方、官方 Sign in with ChatGPT 订阅账户与 Bot CLI 引擎），并扩展出多 Bot 群聊、SQLite 状态、私有文件资料库以及面向自有 Windows 电脑的加密配对远程桌面 Agent。

## 怎么接进 DSH

- **两套 `cordis.patch.yml`，共享旧入口 ID**：
  - 纯路由版（`packages/model-router-plugin/cordis.patch.yml:1-4`）只插入 `id: model-router-galgame`、`name: '@ljwei-stak/dsh-model-router'`，对宿主其余配置零侵入；
  - 完整版（根 `cordis.patch.yml:9-17`）除插入 `id: model-router-galgame`（`name: '@ljwei-stak/dsh-model-route-bot'`）外，还会插入 `id: web-search-auto` 并**直接修改宿主 `id: web` 的配置**（`searchProvider: auto`、`fetchProvider: http`）。
- **六项强注入服务与前端六服务**：`router-core.mjs:30-31` 声明 `inject = ['commands', 'llm', 'tools', 'typert', 'sandboxPolicy', 'sandbox']`；`package.json:29-39` 的 web 半身注入 `dsh-api-remotes`、`dsh-api-session-controller`、layout/sidebar/settings/plugin-manager 六个客户端服务。
- **工具、指令与 `pre-execute` 审批门**：`router-core.mjs:308-699` 注册 13 个 `model_router_*` 工具（`routes`、`plan`、`consult`、`tools`、`tool_install`/`repair`/`uninstall`/`run`、`execute`、`health`、`rerun_step`、`rate`、`team_execute`）与 `/router`、`/tools` 两条指令，并经 `ctx.typert`（`:241-257`）挂出桌面 RPC 与交互终端服务。`router-core.mjs:258-303` 挂载 `tools/pre-execute` 钩子：强制对用户主观评分（`model_router_rate`，明确防 Agent 自评）、CLI 装卸修复、超预算调用、文件写入与无沙箱 `cli-native` 模式弹窗询问人工确认（`kind: 'ask'`）。
- **仅在完整版注册 `ctx.llm` 适配器**：独立 API 提供方（`packages/orchestration/src/ai-providers.mjs:117`，限定宿主 `owner` 身份管理，`:8`）、ChatGPT 官方 OAuth 订阅账户（`packages/orchestration/src/subscription-accounts.mjs:112`）与 Bot CLI 引擎（`packages/bot-engines/src/host-registrations.mjs:136`）均通过 `ctx.llm.registerAdapter` 挂入宿主模型目录。

## 关键实现

- **可审计的启发式评分 + 精确/束搜索 DAG 分配求解器**（`.dsh-plugin/shared/router.mjs:14-69,137-188` 与 `.dsh-plugin/shared/assignment-solver.mjs:1-160`）：`classifyTask`/`assessComplexity` 按中英文关键词规则与长度将任务归为 `vision/math/code/research/summarization/writing` 及 `simple/balanced/complex` 三档，套用固定多目标权重（`OBJECTIVE_WEIGHTS`）与质量底线（`QUALITY_FLOORS`：0.75 / 0.78 / 0.82）；`solveCandidateAssignments` 对拓扑序工作包 DAG 在笛卡尔空间 `≤ 4096` 时做**精确穷举**（`exact-enumeration`），超出时切为带严格 Pareto 支配裁剪和跨依赖切换惩罚（`handoffPenalty = 0.015`）的边界前沿束搜索（`beamWidth = 256`）。只要设定了有限 USD 预算，求解器硬性过滤掉 `pricingKnown !== true` 的未定价候选（`assignment-solver.mjs:69`），拒绝拿瞎猜价格凑预算。可选 LiveBench（`https://livebench.ai`）拉取默认关闭（`dynamicDataEnabled: false`，`router-core.mjs:54-56`）。
- **单一锁文件事务的持久化预算预占**（`.dsh-plugin/shared/router-state.mjs:1-59` 与 `.dsh-plugin/shared/budget-reservations.mjs:1-120`）：状态落盘于 `~/.dsh/model-router/state.json`（保留最近 200 次运行，含 `state.json.lock` 排他锁、15 秒死锁过期回收、临时文件原子替换及损坏隔离 `state.json.corrupt-<ts>`）。并发执行前必须先在锁内登记带 `ownerToken` 与 `ownerPid` 的预占条目（上限 `MAX_EXECUTION_RESERVATIONS = 100`），活跃与未对账中断任务的估算金额都会实时扣减当日/当月可用额度；订阅渠道明确单列统计、不占用 API 美元限额（`budget-reservations.mjs:116-118`）。
- **封闭 15 款官方 CLI 注册表与显式权限边界声明**（`.dsh-plugin/shared/official-tool-registry.mjs:1-60` 与 `.dsh-plugin/shared/security-boundaries.mjs:1-54`）：内置固定白名单 15 款 CLI（`codebuddy-code`、`qwen-code`、`kimi-code`、`claude-code`、`codex`、`minimax-code`、`mimo-code`、`grok-build`、`gemini`、`opencode`、`stepcode`、`pi`、`hermes`、`zcode`、`dsh-tui`），客户端不能传入任意包名或命令；脚本类安装先下载校验再本地暂存执行，绝不管道直喂 shell。权限边界数据层显式向前端披露差异：`gemini` 为 `directOnly` 不包 Harness 沙箱、`codex` 只读模式仍可读当前用户全部可读文件、Windows 沙箱 ACL 仅部分强制（`security-boundaries.mjs:9,15-26`）；可编辑团队运行强制要求干净 Git 仓库 + 独立 Git worktree + Harness 进程沙箱，缺沙箱直接拒绝启动（`:29-35`）。
- **交互 PTY 终端与远程电脑安全配对**：交互终端由 `createRouterTerminals`（`router-core.mjs:126-138`）管理，明确注明**运行在 Harness 沙箱之外**并继承宿主登录环境（仅记录会话元数据、不存输入输出正文）；完整版 `remote-computer-agent/src/secure-pairing.ts:5-25` 用 SQLite 管理配对邀请，固定 2 分钟过期（`PAIRING_TTL_MS = 120_000`）、最多 5 次尝试（`PAIRING_ATTEMPTS = 5`）与上限固定天花板（兑换时不接受对方改写根目录或工具白名单）。

## 为什么它突出

- **声量**：**1,038★ / 39 forks**（2026-12-19 全量实测），是官方 `model` 类目第三座千星原生仓，且为路由子类唯一千星代表。
- **架构路线鲜明**：在纯路由形态下坚持“不侵入 `ctx.llm`、不读 API Key、不替用户做静默黑盒切换”，把模型路由做成可验证的组合优化求解器 + 多进程文件锁预算预占 + 封闭 CLI 沙箱托管，同时保留完整版向上演化为多 Bot 工作区与远程电脑编排的扩展纵深；同类路由分支的架构分野见 [routing-gateway/README.md](README.md)。
- **扩散核实（防同名误判）**：全库虽有 7 条其他名称含 `dsh-model-router` 的插件，但经逐条对照均为独立实现（或他仓分支），本仓目前确证第三方衍生为 **0**。

## 代价与边界

- **极度脆弱的精确 rc 版本钉死**：`package.json:379,384-391` 把 9 个 `@deepseek-ai/*` 依赖写成精确枚举列表（截至 `0.3.0-rc.4`），任何一次 DSH 新 rc 发布都会导致兼容门禁拒绝加载，必须等待作者发新版本（本仓四个月内已高频发到 `v0.87.2`）。
- **产品膨胀与依赖极重**：完整版打包内嵌 13.7 万行 `ds-bot` 运行时、`better-sqlite3` 原生扩展及可选 `@lydell/node-pty` / `playwright`，总源码超 21 万行；且完整版 `cordis.patch.yml:14-17` 会直接改写宿主 `web` 插件的 `searchProvider`/`fetchProvider`，对只想用路由器的用户侵入过重（须刻意改选 `@ljwei-stak/dsh-model-router`）。
- **沙箱边界并非铁板一块**：交互 PTY 终端（`router-core.mjs:126-128`）和 `cli-native` 模式直接以当前操作系统用户权限运行在 Harness 沙箱外；`gemini` CLI 只读路径同样无 Harness 沙箱，Windows 进程沙箱仅部分强制（`security-boundaries.mjs:15-26`）。
- **路由估算依赖人工维护价格且启发式有限**：内建 `MODEL_CATALOG`（`shared/router.mjs:53-69`）仅作初始基线，精准费用预览和硬预算控制需要用户在「模型配置」手工填写并持续更新单价；任务分类与复杂度打分采用确定性正则/长度启发式，并非真实语义理解。
- **插件 ID 冲突风险**：Cordis 入口 ID 保留历史名 `model-router-galgame`，完整版与纯路由版互斥，不可在同一 profile 同时安装。

## 可信度与复现

**读了**：根 `package.json` 全文、根 `cordis.patch.yml`、`packages/model-router-plugin/package.json` 与 `cordis.patch.yml`、`README.zh.md`（前 250 行）、`.dsh-plugin/index.mjs`、`.dsh-plugin/router-only.mjs`、`.dsh-plugin/router-core.mjs`（1–180、230–420、454–480、540–700 行）、`.dsh-plugin/bot-product.mjs`（关键注入与 `ctx.provide`）、`.dsh-plugin/shared/router.mjs`（前 200 行）、`.dsh-plugin/shared/assignment-solver.mjs`（前 160 行）、`.dsh-plugin/shared/budget-reservations.mjs`（前 120 行）、`.dsh-plugin/shared/security-boundaries.mjs` 全文、`.dsh-plugin/shared/official-tool-registry.mjs`（前 60 行 + 15 项 `OFFICIAL_TOOLS` ID 核实）、`.dsh-plugin/shared/router-state.mjs`（前 60 行）、`modules/bot-runtime/SOURCE.json`、`packages/orchestration/src/{ai-providers,subscription-accounts}.mjs`（头部 + `registerAdapter` 核实）、`remote-computer-agent/src/secure-pairing.ts`（前 25 行）。
**没读**：13.7 万行 vendored `ds-bot` 源码全文、`packages/orchestration/` 其余 160+ 文件、`apps/integration-client/` 前端组件、`remote-computer-agent/src/` 传输与桌面注入实现、以及 272 个测试文件。

```bash
git clone --depth 1 https://github.com/Alice-Marx/dsh-model-router.git && cd dsh-model-router
git rev-parse HEAD                                        # 141d2ca5bd80497298f7e8777cdb8c8640e75084
grep -n "export const inject\|name: 'model_router" .dsh-plugin/router-core.mjs
grep -n "registerAdapter" packages/orchestration/src/*.mjs packages/bot-engines/src/*.mjs
cat packages/model-router-plugin/cordis.patch.yml
```

## 待验证

- `@ljwei-stak/dsh-model-route-bot` 与 `@ljwei-stak/dsh-model-router` 两个 npm 包各自的月下载量比例（判断真实用户更多选纯路由版还是完整 Bot 版，待 `live_probe.py` 补采）。
- 完整版与纯路由版在 DSH `0.3.0-rc.4` 真机上的冷启动耗时及 `better-sqlite3`/`node-pty` 预编译二进制在 Windows/macOS 上的安装失败率。
- `remote-computer-agent` 跨局域网/VPN 远程桌面控制的传输加密细节、撤销配对延迟与未确认操作恢复机制。
- `packages/orchestration/src/chatgpt-plan-oauth.mjs` 接入 OpenAI 官方 Sign in with ChatGPT 令牌共享流程的实际权限范围与落盘保护方式。
