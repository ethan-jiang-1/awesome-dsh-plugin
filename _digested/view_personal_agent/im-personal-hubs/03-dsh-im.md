---
kind: card
domain: personal_agent
subcategory: im-personal-hubs
repo: xmanrui/dsh-im
commit: 608e46cfd8706754b518f9452ab912c60b88abae
npm: @xmanrui/dsh-im
evidence: 3
status: active
asof: 2026-12-19
---

# xmanrui/dsh-im — 14 渠道统一 IM 总线与带签名回执的 D2 主动投递/独占收件协议轨

> 证据等级 ★★★（源码级；`xmanrui/dsh-im@608e46cf`，v5.14.1，2026-12-15）。未执行 `npm test` 与真实 IM 平台账号联调；14 渠道接入、D2 `ctx.provide('dshIm')` 协议轨、产物来源校验、会话双向同步、默认访问策略与 HTTP/RPC 边界均经源码逐文件核验。
> 实时声量（2026-12-19）：**4,146★ / 454 forks**（`live-2026-12-19.json` / `stars-2026-12-19.json`，建仓 `2026-08-14`，最近 push `2026-12-14`）；npm `@xmanrui/dsh-im` 近 30 天下载 **113,516**（`2026-11-19`~`2026-12-18`）；⚠ 历史冻结边车（`2026-08-19`）：`54★ / 2,903`。注册表 `edb224dca`（2026-12-19）共命中 **29 个第三方扩散候选**（16 同名 + 13 描述，逐条核验 14 条为真实伴生扩展/消费者/分支）。

![xmanrui/dsh-im 一图总览](03-dsh-im.svg)

## 它替谁解决什么问题

**同时在飞书、微信、钉钉、企微、QQ、Telegram、Discord、WhatsApp、Slack、Matrix、iMessage 或邮箱里驱动同一台本机 DSH，并希望其他插件/定时脚本能直接复用现成 IM 通道做主动投递与私聊同步的个人重度用户与生态插件作者。** 之前的笨办法有三类痛点：

- **每个 IM 装一套独立桥接插件**：每换一个聊天软件就要另配一套凭据、会话映射、审批卡片和文件回传逻辑，甚至因为抢占同一套 WebSocket/设置页槽位而互相冲突。
- **外部定时任务与伴生插件无法安全借道发消息**：定时简报、伴生提醒或工作流审批插件为了往聊天里发一条消息，要么自己重复维护一套平台 SDK 与凭据，要么直接依赖临时的 `sessionId`/Webhook，换个群或重登机器人就断掉。
- **电脑端 Web GUI 与手机端 IM 会话割裂**：在桌面端继续聊由 IM 启动的任务、或者定时任务/子代理完成后的结果，手机端收不到回显，更无法在手机端直接回答待答问题或填写私密凭据请求。

`xmanrui/dsh-im` 把 14 个渠道收拢到单一语义桥（语义消息 / 语义交互 / 带来源证明的出站产物 / 稳定 `botId + targetId` 投递目标）下，并通过 Cordis 服务 `ctx.provide('dshIm', ...)` 把经过指纹校验的主动投递、签名卡片更新与独占文本收件暴露成同机 D2 协议轨。

## 适用面:谁该用、谁别用

- **适合**：需要把本机 DSH 同时接到 2 个以上国内/海外 IM（或单装飞书/微信/钉钉等子集，支持 `--channels` 裁剪构建）的个人主机使用者；希望用稳定的 `botId + targetId` 给定时任务、伴生插件或内部系统提供统一通知/审批入口的开发者；运行 Node `>=22.19` 与 DSH `0.2.0-rc.2`~`0.2.3-alpha.3` Web profile 的环境。
- **不适合**：
  - **把 DSH WebServer 绑定到 `0.0.0.0` 且暴露在不可信网络**的环境——其主动投递 HTTP 端点 `POST /api/dsh-im/delivery/messages` 直接挂在 `ctx.webServer` 上且**无鉴权**（`plugin-src/host/delivery-http.mjs:68-132`，文档 `PROACTIVE_DELIVERY.md:419` 明确警告不可暴露公网）；
  - 需要**全部渠道出厂即 deny-by-default 严格白名单**的零配置强安全场景——源码实测新建飞书/QQ 及钉钉/企微/Slack/Discord/iMessage/Matrix 默认初始访问策略均为 `open`（含命令执行），上线前必须手动在设置页收紧（`plugin-src/host/channels/shared/access-policy-production.mjs:94-119`）；
  - 依赖非飞书渠道使用条件验证投递（`sendChecked`）、交互卡片回执（`deliverCard`）或独占收件（`consumeInbound`）的伴生插件（当前 v1 认证契约仅飞书/Lark 实现，其余渠道返回 `capability-unavailable`）。
- **前置条件**：Node `>=22.19`（`package.json:119-121`）；DSH `web` profile（支持 `connection`、`credentials`、`typertGateway` 宿主服务）；安装 CLI `npx -y github:xmanrui/dsh-im install` 或 `dsh plugin --profile web add @xmanrui/dsh-im`（要求 profile 的 `node_modules` 与当前 `PATH` 上的 `pnpm` 主版本一致，`bin/dsh-im.mjs:94-122`）；iMessage 渠道仅限 macOS 且需读取 `~/Library/Messages/chat.db`。

## 业务价值

- **能算清的**：
  - **极高真实装机量与双轨复用**：2026-12-19 实测 **4,146★ / 454 forks**，npm `@xmanrui/dsh-im` 月下载达 **113,516**（`2026-11-19`~`2026-12-18`）；注册表 `edb224dca` 已长出 **14 条经核验的真实伴生/消费者/企业分支条目**（10 个直接调用 `dsh-im` 的 UI/气泡/通知/监控伴生插件 + 1 个拟人化分支 + 3 个企业工作流分支插件），在 DSH IM 生态中已形成事实上的 D2 协议总线。
  - **1 次安装覆盖 14 渠道并自动迁移旧单渠道包**：`bin/dsh-im.mjs:10-14, 144-148` 安装时自动卸载作者早期分拆的 `@xmanrui/dsh-{feishu,weixin,dingtalk}` 且保留原有凭据与扫码绑定；所有敏感凭据统一托管进 DSH `ctx.credentials`，前端配置面看不到明文。
  - **148,876 行自动化测试覆盖**：仓库自带 **354 个测试文件**（超过 132,576 行源码体量），把渠道协议、访问策略、投递签名与跨版本 API 桥锁在 `node --test` 回归门内。
- **只是预期（推断）**：
  - 统一的 `ctx.dshIm` v1 契约与 `botId + targetId` 抽象有望持续降低第三方提醒、审批与日程类插件的渠道接入成本；但实际长期稳定性取决于 14 个上游 IM 平台接口（尤其是微信 iLink 与 WhatsApp Baileys）的协议漂移频率，本次未做实网压测。

## 一屏事实

| 项 | 值 |
|----|----|
| 条目 / 类目 | `xmanrui/dsh-im` / `notify`（[registry](../../../data/plugins/xmanrui__dsh-im.yml)；注：注册表自述仍写 9 渠道，源码已扩至 14 渠道） |
| 子分类 | `im-personal-hubs`（已入注册表的 IM 实装个人管家与多渠道协议总线） |
| 自述 | 通过二维码或凭据把多平台 IM 机器人接入 DSH，提供统一交互、文件回传、会话同步与主动投递 |
| 实时声量（2026-12-19） | **4,146★ / 454 forks**（建仓 `2026-08-14`，push `2026-12-14`）；npm `@xmanrui/dsh-im@5.14.1` 月下载 **113,516**（`11-19`~`12-18`）；⚠ 08-19 边车 `54★ / 2,903` |
| 扩散（`edb224dca`） | **29 个第三方候选**（16 同名 + 13 描述）；逐条核验 **10 个直接伴生/消费者 + 4 个分支/企业衍生 = 14 真采纳**，另 15 条为同名或独立竞品 |
| 包形态 / 许可 | ESM npm 包 `@xmanrui/dsh-im`（含 `bin/dsh-im.mjs` CLI 与 `cordis.patch.yml`）+ 10 个运行时依赖（含 `@tencent-connect/qqbot-*`、`@wecom/aibot-node-sdk`、`dingtalk-stream`、`@matrix-org/olm`、`imapflow`/`nodemailer`）；**MIT** |
| 代码规模 | 源码 **504 文件 / 132,576 行**（`src/` 305 文件 90,615 行 + `plugin-src/` 197 文件 41,736 行 + `bin/` 164 行 + `worker/` 61 行）；构建产物 `lib/` 2 文件 29,181 行；`test/` **354 文件 / 148,876 行** |
| 宿主兼容 | `engines.node: ">=22.19"`；`dsh.compatibility` 声明 `0.2.0-rc.2` / `0.2.1-rc.2` / `0.2.2-rc.5` / `0.2.3-alpha.3`（`web` profile） |
| repo@commit | `xmanrui/dsh-im@608e46cfd8706754b518f9452ab912c60b88abae`（2026-12-15 +0800） |
| 证据等级 | ★★★ |

## 它到底是什么

**一套把 14 种通信渠道压平到统一语义抽象之上，并向同机其他插件暴露版本化 D2 协议服务的 DSH IM 中枢。** 源码 `plugin-src/host/index.mjs:84-99` 实际挂载 **14 条渠道**（超出注册表 YAML 所写 9 渠道与 `package.json` 所写 10 渠道）：

1. **国内 6 渠道**：飞书/Lark（长连接 + 过程卡片 + 话题 + 语音）、微信（官方 iLink `ilinkai.weixin.qq.com` 扫码与长轮询，`src/channels/weixin/weixin-api.mjs:11-22`）、钉钉（Stream + AI Card）、企业微信智能机器人（`wecom`）、企业微信自建应用（`wecomApp`）、QQ 官方机器人（直接依赖 `@tencent-connect/qqbot-nodejs` 与 `@tencent-connect/qqbot-connector`，`src/channels/qq/qq-runtime.mjs:2`）。
2. **海外与通用 7 渠道**：Slack、Telegram、Discord、WhatsApp（Baileys）、Matrix（含 `@matrix-org/olm` 端到端加密依赖）、iMessage（macOS 读取 `~/Library/Messages/chat.db` 并以 `🤖 DSH\n` 前缀防自聊回环，`src/channels/imessage/imessage-api.mjs:5-9`）、Email（`imap-smtp` 与腾讯 Agent 邮箱 `agent-mail` 双传输，强制白名单，`src/channels/email/config-store.mjs:20-33, 67-90`）。
3. **外部连接器 1 渠道**：AI Office（`office`，使用 `DSH_OFFICE_DEVICE_TOKEN_*` 凭据对接外部设备网关，`src/channels/office/office-controller.mjs:10-13, 49-90`）。

在其之上，系统拆成四层正交能力：`DeliveryService`（跨渠道稳定 `botId + targetId` 投递与 D2 `dshIm` 服务）、`SessionSyncCoordinator`（Web GUI / 定时任务 / 内部通知回合回显至绑定聊天）、语义产物与群历史工具（`dsh_im_return_file` / `dsh_im_group_history` / `dsh_im_group_file`）、以及同机 `ds-bot` 桥接（同步 `ds-bot` 待答问题与飞书交互式秘密请求卡片）。

## 怎么接进 DSH

1. **Bundle 声明与入口（`package.json:50-56, 84-110`、`cordis.patch.yml:1-4`）**：`dsh.bundle.patch` 指向 `./cordis.patch.yml`，仅插入一条 `id: xmanrui-dsh-im` → `@xmanrui/dsh-im`；前端半边通过 `exports["./client"]` 与 `dsh.client`（`platform: "web"`）注入 5 个客户端服务（`connection`、`locale`、`ui-renderer`、`ui-settings`、`ui-workspace`）。
2. **两阶段 Cordis 依赖注入（`plugin-src/host/index.mjs:39-43, 149-218`）**：
   - 硬依赖 `inject = ['connection', 'credentials', 'typertGateway']`；在 `apply()` 中先构造 `DeliveryService` 并立刻 `ctx.provide('dshIm', ...)`（让其他插件尽早发现服务）；
   - 延迟通过 `ctx.inject(['sessionController', 'workspaceController'], activate)` 并发激活全部渠道，另按可用性惰性挂接 `webServer`（HTTP 投递）、`sessionProjections`（会话渠道图标投影）与 `['tools', 'systemPrompt']`（出站文件与群历史工具）。
3. **管理 RPC 与客户端服务化（`plugin-src/management-rpc.mjs:56-88`、`plugin-src/client/index.js:680-731`）**：
   - 全部渠道管理与设置页 RPC 走宿主共享载体 `ctx.connection.fetch.register({ path: '/api/dsh-im/<channel>', methods: ['POST'], requestBody: 'buffered' })`，默认复用宿主浏览器认证与 Host/Origin 校验，支持 `rpcAuthority: 'loopback'` 收紧至本机回环；
   - 客户端注册 `settings.section`（id `xmanrui-dsh-im`，order `21`）与侧栏开关，并额外 `ctx.provide('dshImClient', { version: 1, render, setSettingsVisible, settingsVisible })`（`plugin-src/client/index.js:717-722`），允许伴生 UI 插件接管或嵌入 IM 设置面板。
4. **安装 CLI 的 pnpm 跨大版本防砖检查（`bin/dsh-im.mjs:62-122`）**：在调用 `dsh plugin add --save-exact` 前读取 `~/.dsh/profiles/<profile>/node_modules/.modules.yaml` 比对构建 `pnpm` 主版本与当前 `PATH` 版本，不一致则 fail-closed 拒装并给出重建指令。

## 关键实现

| 模块 | 位置 | 作用与源码实证 |
|---|---|---|
| D2 `dshIm` 服务契约与条件校验 | `plugin-src/host/index.mjs:149-174`, `plugin-src/host/delivery-service.mjs:15, 850-1045` | 暴露 `contractVersion/receiptVersion/inboundVersion/cardVersion: 1` 共 12 方法；`sendChecked` 双校验账号 SHA-256 `expectedFingerprint` 与排序路由 `expectedTargetDigest` 防漂移误投（`L963-1007`）；`deliverCard` 使用进程内 32 字节随机密钥签发防伪卡片回执 `receipt.proof`（`L15, 922-961`）；飞书独占收件 `consumeInbound`/`replyChecked`/`historyChecked` 供外部持久应用接管 |
| 产物来源证明与防 TOCTOU 回传 | `src/channels/shared/semantic/artifact.mjs:9, 142-153, 802-962` | 注册 `dsh_im_return_file` 工具并在 `order: 115` 注入条件上下文；同时监听 `deliverables/presented` 自动接管宿主 `present` 产物；投递前以 `O_NOFOLLOW` 只读打开快照，前后核对 `(dev, ino, size, mtimeNs, ctimeNs)` 身份与整文件 SHA-256（`L921-937`），且在 `tools/result` 错误时回滚释放 |
| 群历史归档的回合所有权绑定 | `src/channels/shared/group-history-access.mjs:4-78, 82-128` | 注册 `dsh_im_group_history` / `dsh_im_group_file`；通过 `agent/inbox/claimed` 与 `session/event` 把归档读权限锁死在当轮入站 `rpcId` 与单一 `groupId` 上，一旦同回合混入 Web/CLI 输入立即 `scope.denied = true`（`L37-39, 62`），杜绝模型伪造群 ID 越权读历史 |
| 上下文注入拆分与会话通道投影 | `plugin-src/host/injected-context.mjs:69-116`, `plugin-src/host/session-channel-projection.mjs:20-46` | 监听 `agent/pre-step` 将内联引用/来源块拆回独立插件消息并将会话级指引入库为 `systemPrompt.context`，拆分失败回退保留内联防丢消息；`sessionChannelProjection` 只从持久化 `event.data.source.rpcId` 前缀解析渠道徽标，明确不从 Web fork 的 `parentSession` 继承来源标签（`L31-44`） |
| 三源回合双向同步与 `ds-bot` 桥接 | `plugin-src/host/session-sync-coordinator.mjs:30-76`, `plugin-src/host/ds-bot-client.mjs:22-148`, `plugin-src/host/delivery-service.mjs:851-916` | 把每轮输入按 `im`/`web`/`internal` 分类，设置文件不可读时 fail-closed 停镜像（`L72-76`）；经 `ctx.connection.createSharedFetchHandler('/api')` 调 `/api/bot` 同步 `ds-bot` 提问与 `secretRequests`，并在飞书私聊以表单卡回填 `secret-set` 且强制 `{ scope: 'bot' }` 隔离范围（`ds-bot-client.mjs:134-136`） |
| 凭据托管与分渠道访问策略种子 | `plugin-src/host/channels/feishu/credential-store.mjs:33-84`, `plugin-src/host/channels/shared/access-policy-production.mjs:48-120` | 凭据写入宿主 `ctx.credentials` 且“先写 Secret 后写 AppID，失败回滚旧值”（`L55-63`）；访问策略种子分渠道分化：`weixin`/`whatsapp`/新建 `telegram`/`email` 为白名单，新建 `feishu`/`qq` 与 `dingtalk`/`wecom`/`wecom-app`/`slack`/`discord`/`imessage`/`matrix` 默认 `open` |
| 内置自更新校验器 | `plugin-src/host/update-service.mjs:24-128` | 只向固定 npm 源拉取 `@xmanrui/dsh-im/latest`（`redirect: 'error'`、元数据 ≤256 KiB），校验 tarball URL 路径与 `sha512-` 完整性哈希，原子写 `0o600` 状态锁且不自行重启宿主 |

核心数据流：

```text
① 入站对话流
   14 平台 SDK / 长轮询 / WS / chat.db / IMAP
     ──▶ evaluateInboundAccess(access-policy) ──▶ HarnessClient(modern-harness-api.mjs)
     ──▶ agent/pre-step(injected-context.mjs 拆块) ──▶ DSH Agent Turn
     ──▶ 渠道原生流式/卡片回复 + dsh_im_return_file(O_NOFOLLOW+SHA-256 校验后上传)

② D2 主动投递与扩展消费流
   伴生插件 ──ctx.dshIm.{send,sendChecked,deliverCard,consumeInbound}──┐
   设置页   ──POST /api/dsh-im-delivery (connection.fetch)─────────────┼─▶ DeliveryService ─▶ 渠道 Adapter ─▶ IM 平台
   外部脚本 ──POST /api/dsh-im/delivery/messages (ctx.webServer,无鉴权)┘
```

## 为什么它突出

只用本仓库自身证据与 `edb224dca` 注册表核验：

- **星标与真实装机双头部**：2026-12-19 实时 **4,146★ / 454 forks**，npm `@xmanrui/dsh-im` 近 30 天下载 **113,516**（对比 2026-08-19 边车 `54★ / 2,903`），配合 **354 个测试文件 / 148,876 行测试**。
- **已验证的 D2 协议轨扩散（29 候选中 14 条真采纳/衍生）**：逐条核验 `edb224dca` 全量 29 个第三方命中：
  - **10 个直接伴生插件与消费者**：`FeatherHunter/dsh-im-companion`（侧栏按 Agent 聚合与状态增强）、`WhatCannotBeSaid/dsh-im-workspace-buttons`（工作区标题栏通道筛选按钮）、`nolighter/dsh-im-bubble`（调主动投递拆气泡）、`ZHUBAI0528/dsh-im-bubble`（挂在 `@xmanrui/dsh-im` 上拆气泡，v0.2.0 附带源码补丁）、`SkyloveQiu/dsh-finreport`（经 8 渠道推财经日报）、`Rukawa15/dsh-session-monitor`（经 `dsh-im` 推送）、`Tino0713/dsh_wechat_bot_talkingabout`（交 `@xmanrui/dsh-im` 发微信）、`spankingsnail/dsh-quickjot`（经 DSH-IM 推微信）、`sweet560/dsh-plugin-wechat-session`（超时经 `dsh-im` 微信兜底）、`Joe-Miller-1314/dsh-companion-heartbeat`（伴生心跳交 `dsh-im` 投递）；
  - **4 个显式分支/企业衍生**：`john-walks-slow/dsh-im-humanize`（基于 4.21.2 拟人化分支）与 `ITC-cloud-soft/biz-ai` 仓内 3 条插件（`#approvals`/`#identity`/`#notify` 均要求配套 `dsh-im` 分支）；
  - 其余 **15 条**为独立竞品或命名重合（如 `MichengAI/dsh-im-connect` 及其 3 个衍生、`BiBoyang/dsh-im-bridge` 及其 1 个衍生、`drscrewdriver/dsh-im-union` 等）。
- **把“防漂移误投”做到了密码学契约级**：`sendChecked` 的账号指纹 + 排序路由摘要、`deliverCard` 的 HMAC 签名回执、`artifact.mjs` 的 `O_NOFOLLOW` + stat 身份 + SHA-256 校验，均为可复用的安全工程样板。

## 代价与边界

1. **主动投递 HTTP 端点无鉴权（源码实锤）**：`plugin-src/host/delivery-http.mjs:68-132` 把 `POST /api/dsh-im/delivery/messages` 直接注册到 `ctx.webServer.register`，既不检查 `Host`/`Origin` 也不做令牌鉴权；虽默认 Web profile 仅监听 `127.0.0.1:3080`，但任何本机进程/跨站脚本（若放开）或在 `host: '0.0.0.0'` 局域网部署下均可直接向已知 `botId + targetId` 群发消息（`PROACTIVE_DELIVERY.md:419` 亦已承认无鉴权）。
2. **文档与源码默认值漂移（`rpcAuthority`）**：`PROACTIVE_DELIVERY.md:421` 称「Connection RPC 默认只允许当前 Host 的回环调用」，但源码 `plugin-src/host/rpc-authority.mjs:8-9` 实际将未配置时的默认值设为 **`'trusted-host'`**（依赖宿主鉴权而非严格强制 `isLoopbackRequest`），只有显式配置 `rpcAuthority: 'loopback'` 才会启用回环硬拦（`plugin-src/management-rpc.mjs:69`）。
3. **9 条渠道默认访问策略为开放（`open`）**：`plugin-src/host/channels/shared/access-policy-production.mjs:94-96, 116-118` 中，新建飞书/QQ 机器人与钉钉/企微/企微应用/Slack/Discord/iMessage/Matrix 的初始策略均为 `direct: open, group: open` 且 `defaultCanExecuteCommands: true`；仅微信、WhatsApp、新建 Telegram 与强制白名单的 Email 为默认收敛。未立即收紧白名单即拉群等于把本机 Agent 暴露给群内任意发言者。
4. **高级 D2 契约能力集中在飞书/Lark**：`sendChecked`、`deliverCard`、`consumeInbound`、`replyChecked` 与 `historyChecked` v1 目前仅飞书/Lark 渠道完整实现，其他渠道返回 `capability-unavailable`（`PROACTIVE_DELIVERY.md:455, 465`）；主动投递亦无历史记录、幂等键或自动重试，微信主动投递强依赖最近一次入站缓存的 `context_token` 且受 1,800 字分段约束（`PROACTIVE_DELIVERY.md:398-405`）。
5. **维护面与依赖体积大**：132,576 行源码横跨 14 个平台协议与 10 个运行时 npm 依赖（含原生/WASM `@matrix-org/olm`、多厂商 SDK 与邮件栈）；iMessage 仅支持 macOS 且需完全磁盘访问权限读 `chat.db`；仓库虽包含 Cloudflare Worker 文件 `worker/random-badge.mjs`（61 行），经核对仅用于 README 徽章展示，不参与运行时。

## 可信度与复现

**读过**：`data/plugins/xmanrui__dsh-im.yml`、`package.json`、`cordis.patch.yml`、`CONTEXT.md`、`PROACTIVE_DELIVERY.md`、`bin/dsh-im.mjs`，以及 `plugin-src/host/` 下 `index.mjs`、`delivery-http.mjs`、`delivery-rpc.mjs`、`delivery-service.mjs`（1-160, 850-1081）、`rpc-authority.mjs`、`injected-context.mjs`、`session-channel-projection.mjs`、`ds-bot-client.mjs`、`session-sync-coordinator.mjs`（1-120）、`update-service.mjs`（1-160）、`modern-harness-api.mjs`（1-120）、`channels/shared/{access-policy-production,rpc}.mjs`、`channels/feishu/credential-store.mjs`、`channels/office/{index,production}.mjs`、`plugin-src/management-rpc.mjs`、`plugin-src/client/index.js`（1-100, 620-732），外加 `src/channels/shared/semantic/artifact.mjs`、`group-history-access.mjs` 与 `weixin/qq/email/imessage/office` 关键入口。**未读**：14 个渠道各自完整 bridge/runtime（约 9 万行中的细节）、`plugin-src/client/channels/` UI 组件与 354 个测试文件内容；未执行 `npm test` 或实网联调。

```sh
git clone --depth 1 https://github.com/xmanrui/dsh-im && cd dsh-im
git rev-parse HEAD   # 608e46cfd8706754b518f9452ab912c60b88abae
npm test
curl -s https://api.npmjs.org/downloads/point/last-month/%40xmanrui%2Fdsh-im
```

## 待验证

- 未实测 `POST /api/dsh-im/delivery/messages` 在 DSH 0.2.2-rc.5 `webServer` 上是否受宿主全局中间件或浏览器 token 拦截（源码层 `delivery-http.mjs` 自身无任何鉴权）。
- 未逐一审计 14 个渠道（尤其是 WhatsApp Baileys、WeCom、Matrix Olm、Slack）各自本地状态文件（`<dshHome>/integrations/dsh-im/`）是否全部不含明文 token 或敏感会话上下文。
- 未验证 `113,516` npm 月下载中自然用户新装与内置自更新器（`update-service.mjs`）频繁发版（已至 v5.14.1）触发的升级拉取占比。
- 未复核注册表 10 个伴生插件中哪些调用 `ctx.dshIm` 公开服务、哪些通过直接读取本地文件或给 `lib/index.js` 打补丁集成。
