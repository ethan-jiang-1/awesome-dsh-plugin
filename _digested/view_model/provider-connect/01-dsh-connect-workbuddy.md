---
kind: card
domain: model
subcategory: provider-connect
repo: dingminhua/dsh-connect-workbuddy
commit: 94cc69de0bd96a6c3fe8dba58c912e5ae461f78a
evidence: 3
status: active
asof: 2026-12-19
npm: dsh-connect-workbuddy
---

# dsh-connect-workbuddy — WorkBuddy 双区直连：借本机 App 解密凭据、子进程风控取链与多账号容错池

> 证据等级：★★★（源码级；`dingminhua/dsh-connect-workbuddy@94cc69de0bd96a6c3fe8dba58c912e5ae461f78a`，2026-12-18，v5.41.1）。
> 数据截止 `edb224dca`（2026-12-19）。星标 **2,745★ / 262 forks**（2026-12-19 全量星标快照实测，建仓于 `2026-08-28`，`2026-08-19` 历史边车未覆盖记 `—`）；npm 包名 `dsh-connect-workbuddy`（实时月下载待 `live_probe.py` 补采）。

![dsh-connect-workbuddy 一图总览](01-dsh-connect-workbuddy.svg)

## 它替谁解决什么问题

已经安装了腾讯 WorkBuddy（或国际版 WorkBuddy AI）桌面客户端、手里有自有账号积分/签到额度或企业套餐，但更习惯在 DeepSeek Harness 里用自己一套会话、工具和插件工作流的个人开发者（尤其是 Windows 与 WSL 开发者）。笨办法是在 WorkBuddy 桌面端和 DSH 之间来回复制代码、手工盯着多个账号哪个限流或积分快过期，或者自己抓包拼接私有客户端请求头（每逢桌面端升级加密字段或风控头就全线失效）。

`dsh-connect-workbuddy` 把本机已登录的 WorkBuddy 国内版与国际版以两个独立供应商（`workbuddy` / `workbuddy-global`）接入 DSH 模型选择器：自动调用本机已安装的桌面端解出 5.6+ 加密凭据、按目录刷新读取每个模型的实时积分倍率与活动徽标、用多账号池在账号级限流（`6004`）时自动换号，并在卡片与输入框内展示只读积分胶囊。

## 适用面：谁该用、谁别用

**适合**：本机已安装并登录 WorkBuddy / WorkBuddy AI 桌面端（或愿经浏览器完成插件自有登录）的个人开发者；Windows（一等目标平台，含 WSL 跨边界支持）、macOS 与 Linux 用户；清楚“每次调用都消耗本人账号真实积分”并愿意自行评估上游非官方客户端风控风险的人。

**不适合**：**不能接受账号受限或封禁风险的个人/企业主号**——插件 README 顶部红字明示“WorkBuddy 已开始限制非官方客户端请求，上游一旦收紧插件可能失效，使用官方客户端始终是最安全的选择”；不适合禁止在宿主拉起本机第三方可执行文件（`ELECTRON_RUN_AS_NODE` 调 WorkBuddy 桌面二进制、`turing_sdk.node` 子进程）的企业安全终端；也不适合期待“零账号白嫖”的用户（插件不提供任何公共账号）。

**前置条件**：DSH 版本 `>=0.1.7-rc.1 <0.4.0-0`（`package.json:20`，0.4.0 线明确拒绝），Node `^22.19.0 || >=24.0.0`（`:19`）；若读取 WorkBuddy 5.6+ 加密凭据或启用真实设备头，本机需安装对应桌面端（非标准路径需配置 `WORKBUDDY_APP_EXECUTABLE` / `WORKBUDDY_TURING_SDK_DIR`）；安装或更新后需重启 DSH，并用 `dsh plugin exec dsh-connect-workbuddy doctor` 核验。

## 业务价值

**能算清的**：国内版与国际版并行双栈在线，省去反复登出切换；每次刷新从上游 `/v3/config` 自动带出逐模型积分倍率、活动标签（如夜间免费）与多模态开关，免于手工查表；开启账号池后，遇账号级限流（`6004`）自动切至健康账号，而遇模型级拥堵（`14003`）则精准止损不把整池账号撞向同一堵墙（`src/upstream.ts:86-115`）；另提供 `status/doctor/logout` 独立 CLI 诊断与 **3 个第三方强耦合伴生/衍生插件**。

**只是预期**（推断，无实测统计）：多账号轮换与真实 Turing 设备头在未来上游风控演进中的长期存活率、相比官方客户端的端到端延迟差异——上游协议属非官方私有接口，无法对未来可用性做长期承诺。

## 一屏事实

| 项 | 值 |
|---|---|
| 条目 | `dingminhua/dsh-connect-workbuddy`（[registry](../../../data/plugins/dingminhua__dsh-connect-workbuddy.yml)），`model` 类 |
| 自述 | 「将本机登录的 WorkBuddy 模型（国内版与国际版）接入 DSH，每次刷新按上游目录读取每个模型的积分倍率，支持逐模型图片输入开关、带自动换号的账号池、手动每日签到，以及卡片与输入框里的只读积分胶囊读数」 |
| 星标 | **2,745★ / 262 forks**（2026-12-19 全量星标快照实测，建仓 `2026-08-28`；⚠ 2026-08-19 边车未覆盖记 `—`） |
| 包形态 | `dsh.bundle.patch`（2 行 `cordis.patch.yml`）+ `dsh.client`（web 卡片/输入栏胶囊）+ CLI `bin: dsh-connect-workbuddy`；已发 npm 包 `dsh-connect-workbuddy` |
| 版本与许可 | `v5.41.1`（MIT，Copyright 2026 LaoDing） |
| 代码规模 | `src/` 下 **125 个 TS/TSX 文件，79,196 行** + `native/turing-sdk/worker.cjs` + `tests/` 下 **305 个测试目录项**（Vitest，CI 含 `windows-latest`） |
| 宿主兼容 | `engines.dsh: >=0.1.7-rc.1 <0.4.0-0`；`peerDependencies` 声明 12 个 `@deepseek-ai/*` + `@earendil-works/pi-ai`（0.85–1.x）+ React 18/19 |
| 仓库 commit | `94cc69de0bd96a6c3fe8dba58c912e5ae461f78a`（2026-12-18，`chore: 发布 5.41.1`） |

## 它到底是什么

**它不是一个薄的 API 转发脚本，而是一套面向腾讯 WorkBuddy 私有桌面端协议深度加固的双区直连适配层（近 8 万行 TypeScript、迭代至 v5.41.1）。**

整套设计围绕三个核心现实约束展开：

1. **客户端协议兼容层**（`src/shim.ts` + `src/upstream.ts` + `src/dsml-recovery.ts`）：DSH 侧经 `@deepseek-ai/dsh-llm-pi-ai` 走标准 OpenAI Completions，请求先进入插件自建的按区隔离回环 shim（`127.0.0.1` 随机端口 + 进程内随机 Bearer 密钥），再由 `upstream.ts`（7,474 行）转换为 WorkBuddy 客户端协议发往 `copilot.tencent.com` / `codebuddy.cn`（国内版）或 `workbuddy.ai`（国际版），同时内建 2,406 行 `dsml-recovery.ts` 修复流式 DSML 工具调用标记。
2. **本机凭据与风控设备头取链**（`src/auth.ts` + `src/at-rest.ts` + `src/turing-sdk.ts`）：因 WorkBuddy 5.6+ 对本机登录文件做了 AES-256-GCM 静态加密且上游校验风控设备头，插件**不内置任何厂商二进制**，而是在运行时定位本机已安装的 WorkBuddy 桌面端——用 `ELECTRON_RUN_AS_NODE=1` 拉起它读取内存态存储密钥，并用独立子进程调用桌面端自带的 `turing_sdk.node` 换取实时 `X-Device-Token`。
3. **可选扩展能力面**：默认全部关闭、需逐项显式授权，包含生图/生视频工具（`workbuddy_draw_image` / `workbuddy_draw_video`，真实扣费）、接管 DSH `web_search` 的搜索提供方，以及把任务转给本机官方 CodeBuddy CLI 执行的 `codebuddy_ask` / `/codebuddy` 桥接。

## 怎么接进 DSH

- **两行 bundle patch，不改默认模型**：`cordis.patch.yml:4-6` 仅插入 `id: dsh-connect-workbuddy`、`name: dsh-connect-workbuddy`；前端半身声明注入 `dsh-client-ui-settings`、`dsh-client-ui-slots`、`dsh-client-locale`（`package.json:71-78`），挂载设置卡与输入框积分胶囊。
- **核心 `inject` 与懒加载扩展**：`src/index.ts:434,437` 顶层声明 `inject = ['llm', 'settings']`，注册双区适配器 `ctx.llm.registerAdapter(['workbuddy'], ...)` 与 `ctx.llm.registerAdapter(['workbuddy-global'], ...)`、可配置提供方清单与 `registerModelDiscovery`（`src/index.ts:6426-6428,6472`）。可选服务（`tools`、`skills`、`web`、`commands`、`sessionProjections`、`webServer`）均用独立 `ctx.inject(...)` 延迟挂载（`src/index.ts:3239-3695`），缺任一服务不拖垮模型通道。
- **Web 控制面路由与权限边界**：`src/web-status.ts:2211-2305` 在 `ctx.webServer` 注册 `/plugins/dsh-connect-workbuddy/*` 精确路由（用量、按号积分、刷新目录/账号、签到、账号池、OAuth、设备 SDK 等）。所有路由统一收口到 `raw()` 骨架（`:2225-2266`），逐请求校验 HTTP 方法与 `requireLoopback`（Host 匹配监听接口或配置 `trustedHosts` + Origin 回环校验，`src/loopback.ts:1-66`）。为适配 DSH 0.2.3+ 宿主进程内无 cookie 读取，仅两条只读路由 `usage` 与 `account-credits` 显式声明 `auth: 'anonymous'`（仍强制经过 `requireLoopback`），所有写/扣费路由保持宿主 `auth: 'required'`（`web-status.ts:2231-2304`）。

## 关键实现

- **双区隔离 + 共享 `pi-ai` 模型身份防思考块退化**（`src/adapter.ts:55-120`）：国内版 `workbuddy` 与国际版 `workbuddy-global` 各自持有独立 shim、目录与凭据库，但统一给模型打上内部身份 `WORKBUDDY_MODEL_IDENTITY = 'workbuddy'`（`:120`）并把该键同步注册进两区的 `pi-ai` 内部表——因为 `pi-ai` 的 `isSameModel` 要求 provider/api/model 全同才保留历史思考块，否则把历史思考降级为普通文本导致跨区续聊上下文暴涨 1.94 倍（issue #59 实测 708K → 1.374M）或 `Unknown provider` 报错（issue #75）。
- **四重加固回环 Shim**（`src/shim.ts:1-19,71-85`）：每个区域各起一个仅绑定 `127.0.0.1` 的随机端口 HTTP 服务（抽到浏览器/fetch 禁用端口时自动重抽，`listenOnClientReachablePort`），对入站请求执行四重检查：Host 回环、Origin 回环、JSON Content-Type、以及与进程内随机密钥的 `timingSafeEqual` 比对；`pi-ai` 只拿进程内随机密钥，真实 WorkBuddy `accessToken` 仅在 shim 内解析，且聊天请求硬性禁止携带 `refreshToken`（`src/upstream.ts:9`）。
- **只读借壳解密 5.6+ 桌面端加密凭据与所有权隔离**（`src/auth.ts:1-33,148-160` 与 `src/at-rest.ts:1-37,58-71,786-838`）：扫描本机 WorkBuddy auth 目录及其带时间戳备份文件按 `uin` 去重，且严格区分凭据所有权（`owner`）——插件自己登录的会话写入 `$DSH_HOME/.workbuddy-auth.<region>.json`（Windows 经 `src/windows-acl.ts` 收紧目录 ACL）并允许自动续期；**桌面端与导入凭据坚持只读，绝不拿其 `refreshToken` 去上游轮换**（避免把桌面 App 踢下线，过期抛 `WorkBuddyReadOnlyCredentialError`）。遇 5.6+ `{$wbEncrypted: 1, envelope}` AES-256-GCM 密文时，识别 Windows 5.12+ `.NET` 引导器路径校正（`at-rest.ts:58-71`）与 macOS `CFBundleIdentifier` 校验（`:33`），以 `ELECTRON_RUN_AS_NODE=1`（WSL 经 `WSLENV` 透传，`:829-837`）执行 `process._linkedBinding('electron_browser_workbuddy_storage').loggerGet()`（`:798`）取回构建期密钥派生 32 字节 AES 密钥，纯内存缓存不落盘。
- **子进程隔离调用本机 Turing Shield 原生 SDK**（`src/turing-sdk.ts:1-49,70-159` 与 `native/turing-sdk/worker.cjs`）：不随包分发任何厂商 DLL/`.node`，仅探测本机已装 WorkBuddy 的 SDK 目录，在独立 Node 子进程中加载 N-API 模块获取 `X-Device-Token`（防 ABI 不兼容或挂起拖垮宿主进程；总超时 20s、内存缓存 TTL 10 分钟、提前 15 秒预热、异常时 24 小时内旧值降级 `stale` 且永不落盘）。真实设备头与虚拟 `X-Machine-ID`/`X-Session-ID` 互斥发送（`:15-19`）。
- **账号级限流（`6004`）与模型级拥堵（`14003`）分流 + 防误扣费规则**（`src/upstream.ts:83-115,554-570` 与 `src/account-pool.ts:1-33,48-140`）：目录优先读 `/v3/config`（降级 `/v2/enterprises/personal/models`）拿实时倍率与活动徽标；账号池规则把 `6004` 记为账号暂时出池并按上游返回时间冷却、`14003` 判为模型全局拥堵不触发跨号撞墙；明确规定 **`creditMultiplier` 缺失绝不当作 0（免费）**，无免费模型时不静默回退收费模型跑批量测试（`account-pool.ts:15-21`）。

## 为什么它突出

- **声量**：**2,745★ / 262 forks**（2026-12-19 全量实测，建仓仅 3 个多月），位列 `model` 类目第 2、全库原生仓前 20；在全库 16,390 条目中，共有 **118 条**提及 `workbuddy`，它是该细分的绝对事实标杆。
- **强耦合衍生与伴生环**：在 `edb224dca` 下已出现 **3 条直接挂靠本插件的社区扩展/分支**——`Andyfree-98/dsh-checkin-workbuddy`（输入框常驻按钮直接调用本插件签到路由）、`Roozenlz/dsh-connect-workbuddy-gateway`（将本插件注册的模型以 OpenAI/Responses/Anthropic/Gemini 四协议再暴露为固定端口 HTTP 网关）与 `JYXxXYXxX/dsh-workbuddy-bili-bridge`（分支加本地代理归属上下文压缩）。
- **工程纪律与防错深度**：近 8 万行 TS + 305 个测试项、一等 Windows/WSL 支持、不夹带闭源二进制而就地借壳解密与子进程隔离 N-API、凭据 owner 只读红线与四重回环围栏，把非官方直连的工程安全与可诊断性做到极高水准；同赛道横向格局见 [provider-connect/README.md](README.md)。

## 代价与边界

- **账号封禁与协议断裂是根本风险**：依赖腾讯 WorkBuddy 客户端非公开接口，README 明确提示上游已开始限制非官方客户端；即使携带真实 `X-Device-Token`，依然没有官方授权保障，存在限流、功能受限或封号风险（用户自担）。
- **重度绑定本机桌面客户端演进**：从 5.6 静态加密、5.12 Windows .NET 引导器到 `/v3/config` 协议与 Turing SDK，每次桌面端大改都可能触发大面积失效并倒逼插件紧跟发版（本仓不到四个月已发至 `v5.41.1`，`CHANGELOG.md` 达 1.31 MB）。
- **进程执行面要求**：在开启加密凭据解密或 Turing SDK 时，插件会通过 `execFile`/`spawn` 调用本机 WorkBuddy Electron 二进制（`ELECTRON_RUN_AS_NODE=1`）和子进程 worker 加载原生模块；开启 `codebuddy_ask` 时会拉起本机 CodeBuddy CLI；在严格白名单/EDR 管控的企业机上可能触发告警或拦截。
- **真实扣费能力须审慎开启**：`workbuddy_draw_image` / `workbuddy_draw_video` 虽默认关闭，但一旦在设置页勾选即允许模型自主调用并消耗账号真实积分。
- **两条只读路由采用 `auth: 'anonymous'`**：为兼容 DSH 0.2.3+ 宿主进程内读取，`usage` 与 `account-credits` 仅受 `requireLoopback`（Host/Origin/监听地址）保护，**本机其他进程可免登录读取积分摘要与账号昵称**（虽不含 token 材料，但存在本机侧信息暴露面）；若在反代下误配宽松 `trustedHosts` 会放大该范围。

## 可信度与复现

**读了**：`package.json`、`cordis.patch.yml`、`README.md`、`src/index.ts`（注入声明、双区 `registerAdapter`、可选能力挂载与路由注册点）、`src/adapter.ts`（前 120 行双区路由与 `WORKBUDDY_MODEL_IDENTITY`）、`src/auth.ts`（前 160 行扫描与 owner 只读策略）、`src/at-rest.ts`（前 140 行 + 786–838 行 `ELECTRON_RUN_AS_NODE` 与 `loggerGet` 密钥提取）、`src/turing-sdk.ts`（前 160 行子进程与 TTL/退避机制）、`src/shim.ts`（前 85 行四重回环加固）、`src/upstream.ts`（前 120 行错码分流 + 525–575 行端点与 `/v3/config`）、`src/account-pool.ts`（前 140 行规则与防误扣费）、`src/loopback.ts`（前 120 行 Host/Origin/`trustedHosts`）、`src/web-status.ts`（前 80 行 + 2210–2315 行统一路由骨架与 `auth: 'anonymous'` 说明）、`src/status-paths.ts`（前 45 行）。
**没读**：`src/dsml-recovery.ts`（2,406 行）状态机全文、`src/image-tool.ts`/`src/video-tool.ts`/`src/cli-bridge/` 全文、`src/client/*.tsx` 前端组件、`native/turing-sdk/worker.cjs` 与 305 个测试文件内容。

```bash
git clone --depth 1 https://github.com/dingminhua/dsh-connect-workbuddy.git && cd dsh-connect-workbuddy
git rev-parse HEAD                                        # 94cc69de0bd96a6c3fe8dba58c912e5ae461f78a
grep -n "registerAdapter" src/index.ts
grep -n "ELECTRON_RUN_AS_NODE\|loggerGet" src/at-rest.ts
grep -n "auth: 'anonymous'" src/web-status.ts
```

## 待验证

- `dsh-connect-workbuddy` 的 npm 月下载量（待 `live_probe.py` 补采）。
- 上游 WorkBuddy 风控在「真实 Turing SDK 设备头」与「虚拟 `X-Machine-ID`」两档下的实测拦截率差异（本卡仅审计源码，未联机打真实腾讯接口）。
- `src/cli-bridge/` 下 `codebuddy_ask` 的沙箱与工作目录隔离边界细节。
- 跨 WSL 场景下调用 Windows 侧 `WorkBuddy.exe` 解密与 `turing_sdk.node` 取链的实际冷启动延迟与权限兼容性。
