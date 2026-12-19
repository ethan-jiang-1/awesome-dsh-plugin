---
kind: card
domain: personal_agent
subcategory: im-personal-hubs
repo: tencent-connect/dsh-qqbot
commit: 0f84f1f5610cfae8a24ea3c9ac2a280ac8e762a7
npm: @tencent-connect/dsh-qqbot
evidence: 3
status: active
asof: 2026-12-19
---

# tencent-connect/dsh-qqbot — QQ 开放平台官方通道：一次扫码绑定 + 12 段洋葱中间件 + 跨 0.2→0.3 宿主适配

> 证据等级 ★★★（源码级；`tencent-connect/dsh-qqbot@0f84f1f5`，v0.5.6，2026-12-18）。未执行 `vitest run` 与真实 QQ 开放平台扫码联调；非阻塞扫码绑定、`cordis.patch.yml` AST 持久化、12 段中间件、审批/提问瀑布、路径白名单与 0.2→0.3 宿主适配层均经源码逐文件核验。
> 实时声量（2026-12-19）：**688★ / 89 forks**（`stars-2026-12-19.json` / `radar-9dd2d8e54-to-edb224dca-2026-12-19.json`，建仓 `2026-08-14`，最近 push `2026-12-18`）；npm `@tencent-connect/dsh-qqbot` 近 30 天下载 **32,025**（`2026-11-19`~`2026-12-18`）——Sync 0009 增量雷达原生新星榜第 1 名；⚠ 历史冻结边车（`2026-08-19`）：无记录（缺口）。注册表 `edb224dca` 命中 **16 条第三方条目**（含 10 条明确基于该包二次开发/补丁扩展/依赖的条目）。

![tencent-connect/dsh-qqbot 一图总览](04-dsh-qqbot.svg)

## 它替谁解决什么问题

**想把本机 DSH 最快接入官方 QQ 机器人（私聊流式对话 + 群聊 `@` 触发 + 端内审批与提问按钮），但不想手工在开放平台折腾公网 Webhook、配置凭据环境变量、或者每换一个 DSH 版本就修一次宿主 API 断层的个人使用者与 QQ 生态插件开发者。** 常见的笨办法有三个痛点：

- **冷启动门槛高且容易卡死宿主**：手工创建 QQ 机器人、抄写 `AppID`/`AppSecret`、写进 profile 配置步骤繁琐；若插件在启动钩子 `apply()` 里同步等待用户扫码，会直接卡死 DSH `loader.await()` 导致桌面端进不去主界面。
- **QQ 平台协议细碎规则极易踩坑**：同一条 `msg_id` 被动回复有次数与时效上限、群聊不支持流式消息、工具审批和 `ask_user_question` 需与桌面端并行竞态且防旧卡片重放、会话空闲回收或热重载时容易撞上宿主写句柄占用。
- **跨 DSH 0.2.x → 0.3.0 升级断裂频繁**：宿主从 `0.2.0-rc.2` 演进到 `0.3.0-rc.1` 期间，连续调整了 `session.events → snapshotEvents()`、`dsh-agent-presets` 改名与 `dsh-session/fork` 子路径移除，硬编码调宿主接口的插件每次升级都会崩溃。

`tencent-connect/dsh-qqbot` 由 QQ 开放平台官方组织（`tencent-connect`）维护，用 `@tencent-connect/qqbot-connector` 实现非阻塞一次扫码绑定并原子写回 profile 触发 HMR 重载，以 12 段官方 SDK 洋葱中间件与独立 `HostAdapter` 能力探测层把 QQ 通道收敛成 1.5 万行干净的 TypeScript 实现。

## 适用面:谁该用、谁别用

- **适合**：以 QQ 私聊/群聊作为日常主入口、希望开箱获得官方 WebSocket 长连接、私聊流式回复、群聊 `@` 触发、双向提问/按钮审批与文件回传的个人桌面用户；以及需要参考 DSH `0.2.0-rc.2`~`0.3.0-rc.1` 跨版本能力探测写法、端内 5 席位注册与 `ctx.connection.fetch` 共享通道 RPC 契约的插件作者。
- **不适合**：
  - **要求全渠道出厂即 deny-by-default 严格零信任、或要求凭据绝不落明文 YAML** 的安全敏感环境：手工环境变量方式下 `c2cMode`/`groupMode` 默认均为 `open`（`src/config.ts:127-133, 154-159`），即便扫码绑定也仅把 `c2cMode` 收紧为扫码者白名单而保留 `groupMode: 'open'`（`src/setup/persist.ts:276-286`），且 `appSecret` 以明文写入 profile 的 `cordis.patch.yml`（`0o600`，未走 `ctx.credentials`）；
  - 需要**在一个插件里同时接入微信/飞书/钉钉/Telegram 等多平台**的用户（本包严格单通道聚焦官方 QQ Bot）；
  - 希望通过官方 Cordis 服务契约（`ctx.provide`）无侵入挂载自定义表情包、长期记忆或出站改写的下游扩展作者（本包未暴露 `ctx.provide` 扩展槽，社区扩展不得不改安装后源码或直接 fork）。
- **前置条件**：Node `>=20.3.0`（`package.json:239-241`）；DSH `>=0.2.0-rc.2`（验证覆盖 `0.2.0-rc.2`、`0.2.2-rc.1` 与 `0.3.0-rc.1`）；需要 QQ 开放平台机器人（可通过端内扫码自动创建/绑定，或手工提供 `QQBOT_APPID` / `QQBOT_SECRET`）；若要启用 `qqbot_describe_image` 识图工具需另行配置多模态 `llm-pi-ai` provider（默认关闭，`src/config.ts:171-187`）。

## 业务价值

- **能算清的**：
  - **Sync 0009 原生新星第 1 名与高装机量**：2026-12-19 实测 **688★ / 89 forks**，npm `@tencent-connect/dsh-qqbot` 近 30 天下载达 **32,025**（`2026-11-19`~`2026-12-18`），反映出官方出品 + 扫码零配置路径带来的强安装转化。
  - **已经形成 10 条注册表下游衍生与伴生扩展**：`edb224dca` 全量 16 条匹配条目中，**6 条直接依赖/补丁扩展官方包**（群闸门、表情包、拆气泡、热搜、MC 运维群控）+ **3 条显式 fork 与 1 条 fork 整合包**，成为 QQ 赛道的官方事实基座。
  - **10,715 行 Vitest 单测与明确兼容矩阵**：生产代码 14,932 行配 63 个测试文件（10,715 行），`package.json:258-264` 逐版本记录了 `0.2.0-rc.2` / `0.2.2-rc.1` / `0.3.0-rc.1` 的已验与待验边界。
- **只是预期（推断）**：
  - 官方团队同步维护底层 `@tencent-connect/qqbot-nodejs`、`@tencent-connect/qqbot-connector` 与本插件，遇到 QQ 开放平台接口升级或 DSH 大版本演进时预计跟进更快；但长期社区扩展体验是否会从“源码打补丁/fork”收敛为官方扩展接口，目前尚无代码证据支撑。

## 一屏事实

| 项 | 值 |
|----|----|
| 条目 / 类目 | `tencent-connect/dsh-qqbot` / `remote`（[registry](../../../data/plugins/tencent-connect__dsh-qqbot.yml)） |
| 子分类 | `im-personal-hubs`（已入注册表的 IM 实装个人管家与官方通道基座） |
| 自述 | QQ 开放平台官方 DSH 通道插件：一次扫码绑定机器人，支持私聊流式回复、群聊 `@` 触发、分类型访问控制与重启免扫码 |
| 实时声量（2026-12-19） | **688★ / 89 forks**（建仓 `2026-08-14`，push `2026-12-18`）；npm `@tencent-connect/dsh-qqbot@0.5.6` 月下载 **32,025**（`11-19`~`12-18`，Sync 0009 原生新星 #1）；⚠ 08-19 边车无记录 |
| 扩散（`edb224dca`） | 命中 **16 条第三方条目**：6 条直接伴生/补丁扩展 + 3 条显式 fork + 1 条 fork 整合包 = **10 条真衍生/依赖**，另 6 条为独立命名相近 QQ 桥 |
| 包形态 / 许可 | ESM TypeScript npm 包 `@tencent-connect/dsh-qqbot`（`tsc` + `tsdown` 构建出 `lib/index.js` + `lib/client.js`）；5 个运行时依赖（`@tencent-connect/qqbot-connector@1.2.0`、`@tencent-connect/qqbot-nodejs@^1.1.0`、`js-yaml`、`yaml`、`qrcode`）；**MIT** |
| 代码规模 | `src/` 生产代码 **118 文件 / 14,932 行** TS；测试 **63 文件 / 10,715 行** TS（Vitest） |
| 宿主兼容 | `engines.node: ">=20.3.0"`；`peerDependencies` 要求 `@deepseek-ai/dsh-{agent,llm,session} >=0.2.0-rc.2`，声明兼容 `0.2.0-rc.2` / `0.2.2-rc.1` / `0.3.0-rc.1` |
| repo@commit | `tencent-connect/dsh-qqbot@0f84f1f5610cfae8a24ea3c9ac2a280ac8e762a7`（2026-12-18 +0800） |
| 证据等级 | ★★★ |

## 它到底是什么

**腾讯 QQ 开放平台团队用官方 Node SDK 打造的原生 DSH QQ 协议驱动：以“非阻塞扫码落盘 + 宿主 HMR 自启”解决首启绑定，用 12 段洋葱中间件承接 QQ 平台规则，再用可探测的 `HostAdapter` 桥接 DSH 会话、流式输出、审批与提问瀑布。**

整体链路清晰收口在单个进程内（无外部常驻守护进程）：

```text
QQ 开放平台 (C2C 私聊 / 群聊 @bot / 互动按钮)
  ⇄ @tencent-connect/qqbot-nodejs (WebSocket 长连接 + 12 段洋葱中间件)
  ⇄ im-qqbot 插件 (SessionManager + HostAdapter + TurnTracker + ReplyLimiter)
  ⇄ DSH 宿主 (agents · session/event · agent/assistant-stream · approval/request · user-questions/request)
  ⇄ 浏览器设置页 / 左侧栏 / 右侧绑定 Tab (经 ctx.connection.fetch /api/dsh-qqbot/{bind,account,config})
```

核心状态落盘分两类：凭据与访问策略通过 `eemeli/yaml` Document AST 原地写回所在 profile 的 `cordis.patch.yml`（`0o600`），借助文件 mtime 变化触发宿主热更新重载；会话映射（`sessionKey → sessionId`）、模型偏好与限时配对码状态保存在 `~/.dsh-qqbot/` 下独立 JSON 文件中。

## 怎么接进 DSH

1. **Bundle 补丁与环境变量占位（`cordis.patch.yml:13-27`、`src/index.ts:18-30`）**：`package.json:250-256` 声明 `dsh.bundle.patch: "./cordis.patch.yml"` 与 `dsh.client.platform: "web"`。补丁插入 `id: im-qqbot`（`@tencent-connect/dsh-qqbot`），`appId`/`appSecret` 缺省填 `__FROM_ENV__`，启动时优先从配置读取，回退读 `QQBOT_APPID`/`QQBOT_SECRET`。
2. **极简硬注入 + 非阻塞首启绑定（`src/index.ts:19, 33-75`）**：插件顶层只声明 `inject = ['agents']`。当未配置凭据时，**绝不在 `apply()` 里 `await` 扫码结果**——同步注册完绑定页路由后即返回，让插件 fiber 立即进入 ACTIVE、不卡住 Desktop/Web 启动；扫码完成后由异步回调写盘触发 HMR，写盘失败才退回内存中直接 `bootstrapGateway()`。
3. **宿主共享通道 RPC（`src/rpc-carrier.ts:70-118`）**：通过 `ctx.inject(['connection'])` 在 `ctx.connection.fetch` 上注册 3 条精确 POST 路由（`/api/dsh-qqbot/bind`、`/api/dsh-qqbot/account`、`/api/dsh-qqbot/config`），使用 `client-request` / `server-response` 信封，**把 Host/Origin 来源校验与浏览器鉴权完全交由宿主前置执行**，插件不自建 HTTP 认证围栏。
4. **全局事件、双瀑布与工具注册（`src/gateway/bootstrap.ts:137-159, 205-212`）**：以 `{ global: true }` 监听 `session/event` 与瞬态 `agent/assistant-stream`（实现私聊打字机流式推送），以 `{ global: true, prepend: true }` 挂载 `approval/request` 与 `user-questions/request` 瀑布（非 QQ 会话直接 `next()` 交给 Web/TUI）；惰性 `ctx.inject(['tools', ...])` 注册 `qqbot_send_file` 与 `qqbot_describe_image`。
5. **端内 5 席位装配（`src/client/seats.ts:30-97`）**：在前端挂载 `settings.section`（id `qqbot`，order 7）+ `settings.section.icon`、右侧栏 `sidebar.right.pane.tab`（绑定向导），并在 `ctx.inject(['layout'])` 子 fiber 中挂载 `main` 主面板、`sidebar.panellist`（order 10）与 `plugins.detail.actions` 快捷入口。

## 关键实现

| 模块 | 位置 | 作用与源码实证 |
|---|---|---|
| 非阻塞扫码状态机与 AST 事务写盘 | `src/setup/binding-service.ts:50-154`, `src/setup/persist.ts:109-197, 276-330` | 协议轮询仅在宿主进程执行（`appSecret` 不出宿主）；`editProfilePatch` 用 `yaml` AST 原地修改 `im-qqbot` 节点，保留 `!!js` 标签与注释，遇共享锚点或非法顶层 fail-closed 拒写，采用 `0o600` 临时文件原子 `rename` + 最多 3 次乐观并发重试 + 读回校验与自动回滚；扫码带 `userOpenid` 时自动将 `c2cMode` 设为 `allowlist` |
| 12 段 SDK 洋葱中间件链 | `src/gateway/middleware-setup.ts:31-149` | 严格编排顺序：`errorHandler` → `messageFilter` → **限时配对码认领拦截（先于访问控制，允许新成员自认领加白）** → `accessPolicy`（空名单 fail-closed）→ **`historyBuffer`（先于 `@` 门控，`recordOnSkip: true` 保留未 `@` 群上下文）** → `mentionGate` → `contentSanitizer` → 三层 `rateLimiter` → `slashCommand` → `questionAnswer` → 排队/插话模式（`queue` 合并 vs `agent.steer()`）→ `typingIndicator` → `quoteRef` → `attachmentProcessor` → `envelopeFormatter` |
| 跨版本 `HostAdapter` 探测层 | `src/host/adapter.ts:148-318` | 统一屏蔽 0.2.x → 0.3.0 漂移：`snapshotEvents()` 回退 `events`；优先调 `agentPresets.serviceFor` 实例方法再回退动态导入旧包；`buildForkSeed` 先查 `@deepseek-ai/dsh-session` 包根再回退已移除的 `./fork`；经 `sessionPersistence.stat` 判定存在性（不争写句柄）、经 `workspaceRegistry` 挂载侧栏并感知/恢复归档会话 |
| `SessionManager` 并发与写句柄交接 | `src/session/session-manager.ts:76-138` | `sessionKey` 升级为随机 `session-<UUID>` 存 `model-prefs.json`（兼容旧 SHA-256 派生 ID 迁移，防止跨进程撞写）；`inflight` singleflight 防止命令与消息并发建双 Agent；`disposing` 映射等待写句柄释放（上限 5s）+ `[100, 250, 500]ms` 重试跨越 `already owned by an active write handle` 竞态 |
| 审批与提问双瀑布通道 | `src/features/approval-channel.ts:97-255`, `src/features/question-channel.ts:158-160` | 审批通道从 `session.snapshotEvents()` 按 `callId` 回查完整命令并附 8 位随机 `nonce` 发「允许一次 / 拒绝」双按钮（无 allow-always），发送失败返回 `unavailable`（fail-closed）；`QuestionChannel` 逐题推进，与 Web 端竞态先答先赢，兼容 `ASK_ABORTED`/`ASK_TIMED_OUT` 语义 |
| 符号链接安全文件发送与交付物投递 | `src/media/send-file-tool.ts:121-181`, `src/media/send-media.ts:39-130`, `src/gateway/bootstrap.ts:106-126` | `qqbot_send_file` 与 `present` 交付物共用 `send-media.ts`：强锁当前会话对端（禁止跨聊发送），`realishPath` 逐级 `realpathSync` 防目录符号链接逃逸，默认仅放行 `MEDIA_ROOT + cwd + extraRoots`；配合 `ReplyLimiter({ limit: 4 })` 管控单 `msgId` 被动回复额度并自动降级主动推送 |
| 密码学限时配对码与撤销围栏 | `src/runtime/account-service.ts:14, 30-100`, `src/runtime/pairing-service.ts:5-126` | 用 `randomBytes(4)` 生成 10 分钟 TTL 邀请码（最多 20 批，状态落 `~/.dsh-qqbot/pairing-<sha256>.json`），支持 `owner`/`allow-c2c`/`allow-group` 三类用途，带 `revokedOpenids` 围栏防止已移除成员用旧未过期邀请码重新加白 |

## 为什么它突出

只用本仓库自身证据与 `edb224dca` 注册表核验：

- **官方组织背书 + Sync 0009 原生新星第 1 名**：隶属 `tencent-connect` 官方组织，与底层 `@tencent-connect/qqbot-nodejs`、`@tencent-connect/qqbot-connector` 同步演进；2026-12-19 实时 **688★ / 89 forks**，npm 月下载 **32,025**（`2026-11-19`~`2026-12-18`）。
- **已长出 10 条注册表下游衍生与扩展生态**：在 `edb224dca` 全量 16 条匹配条目中，包括 **6 个直接挂在官方包之上的扩展/消费插件**（`TONG5395/dsh-qqbot-expands` 群闸门、`kakabuxiangdong/qq-bot-pro` 表情包/记忆、`Daphne999/dsh-qq-waifu` 拆气泡、`wu1yi2fan/dsh-qqbot-suite` 工具黑白名单、`xiachengs/dsh-qqbot-hot` 热搜、`mogutofu/dsh-mc-server-ops` MC 群控）、**3 个显式 fork**（`zaofan-make/dsh-qqbot`、`chaorenzeng/dsh-qqbot`、`SuperChipper/dsh-dungeon-master`）及 1 个打包 `@zaofan/dsh-qqbot` 的整合包（`FanFFF/dsh-qqbot-plus`）。
- **高质量跨版本工程细节**：14,932 行 TS 配 10,715 行 Vitest 测试，已率先完成 DSH `0.3.0-rc.1` 类型与换模型 fork 对照回归（`package.json:263`），其非阻塞绑定、AST 事务写盘与 `HostAdapter` 探测层均可直接借鉴。

## 代价与边界

1. **出厂 Schema 默认开放且扫码不锁群聊（源码实锤）**：`src/config.ts:127-133, 154-159` 中 `c2cMode`、`groupMode`、`commandMode` 缺省值全为 **`'open'`**。手工用环境变量配置时若忘改白名单，任何能联系该机器人的人都可驱动本机 Agent；即便走端内扫码绑定，`overwriteC2cAllowlist()`（`src/setup/persist.ts:276-286`）也只把 `c2cMode` 切到 `allowlist`，**群聊 `groupMode` 仍保持 `'open'`**（仅靠 `requireMention: true` 门控，拉进群后任意群成员 `@` 即可触发）。
2. **审批按钮身份校验依赖启动期配置快照且仅在白名单模式生效**：`src/features/approval-channel.ts:204-209` 校验点击者 `group_member_openid ?? user_openid` 时读取的是 `this.config.access` 且仅在 `c2cMode === 'allowlist'` 时拦截——在 `open` 模式下群内任意成员均可点击「允许一次」放行待审工具调用；且若白名单修改未触发 HMR 重载（如开发模式），内存中的 `this.config.access` 不会与 `AccountAccessService.currentAccess()` 实时同步。
3. **`appSecret` 明文写入 `cordis.patch.yml`**：`src/setup/persist.ts:322-323` 将 `appId`/`appSecret` 直接作为明文字符串写入 profile 的 `cordis.patch.yml`（虽用 `fchmodSync(fd, 0o600)` 限制文件权限，但未接入 DSH `ctx.credentials` 凭据域）；开发模式源码加载无 profile 目录时无法持久化，重启即丢（`L312-316`）。
4. **未暴露 `ctx.provide` 扩展服务槽**：源码中无任何插件级公开扩展点，导致社区想要加群聊频控、气泡拆分或表情包时只能走“修改 `node_modules` 安装文件补丁”（如 `qq-bot-pro` 改 6 个文件、`dsh-qq-waifu` 改出站链）或维护全量 fork，官方发版升级易碎裂。
5. **QQ 平台固有约束与 0.3.0-rc.1 待验收项**：群聊永久关闭流式（`src/config.ts:96`）、单 `msg_id` 被动回复上限 4 次（`src/gateway/bootstrap.ts:106`）、单条消息默认按 4,500 字分段；`package.json:263` 亦坦承 `0.3.0-rc.1` 下的 UI 席位界面与 `/compact` 压缩解析仍待运行时验收。

## 可信度与复现

**读过**：`data/plugins/tencent-connect__dsh-qqbot.yml`、`package.json`、`cordis.patch.yml`、`cordis.yml`、`src/index.ts`、`src/config.ts`、`src/rpc-carrier.ts`、`src/gateway/{bootstrap,middleware-setup}.ts`、`src/host/adapter.ts`、`src/setup/{binding-service,persist}.ts`（前 330 行）、`src/features/{approval-channel,question-channel}.ts`、`src/media/{send-file-tool,send-media}.ts`、`src/runtime/{account-service,pairing-service}.ts`、`src/session/session-manager.ts`（前 160 行）与 `src/client/seats.ts`。**未读**：`src/transport/` 出站流式/分段细节、`src/client/` 其余 UI 组件、`src/commands/` 斜杠命令实现与 63 个 Vitest 测试文件；未执行 `vitest run` 或真实 QQ 扫码联调。

```sh
git clone --depth 1 https://github.com/tencent-connect/dsh-qqbot && cd dsh-qqbot
git rev-parse HEAD   # 0f84f1f5610cfae8a24ea3c9ac2a280ac8e762a7
npm test
curl -s https://api.npmjs.org/downloads/point/last-month/%40tencent-connect%2Fdsh-qqbot
```

## 待验证

- 未读底层依赖 `@tencent-connect/qqbot-connector@1.2.0` 与 `@tencent-connect/qqbot-nodejs@^1.1.0` 的源码，未核验扫码轮询加密解密与官方网关重连退避细节。
- 未实测 DSH `0.3.0-rc.1` 运行时下 5 个前端 UI 席位渲染与 `/compact` 手动压缩解析是否完全正常（仓库 `package.json:263` 已显式标为待验收）。
- 未在真机群聊下实测 `c2cMode: 'open'` 时非发起者点击审批按钮以及 `allowlist` 修改触发 HMR 前的审批权限窗口。
- 未验证 `32,025` npm 月下载中独立安装与下游整合包/依赖拉取各自占比。
