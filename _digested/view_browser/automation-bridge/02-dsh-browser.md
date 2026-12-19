---
kind: card
domain: browser
subcategory: automation-bridge
repo: omdsh-dev/dsh-browser
commit: f6785b6b19aadfa3806a78b36af9450e1c287aa0
evidence: 3
status: active
asof: 2026-12-19
npm: none
---

# dsh-browser — 侧栏双向浏览器桥:27 原生工具 + `nonce` 不可信围栏 + 细粒度 CDP 审批

> 证据等级:★★★(源码级;`omdsh-dev/dsh-browser@f6785b6b19aadfa3806a78b36af9450e1c287aa0`,2026-12-15,插件位于 `packages/browser/bridge-browser/`,配套扩展位于 `extensions/dsh-browser/`)。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 星标 **1,250★*** / **102 forks** 为 **2026-12-19 实时快照实测**(`live-2026-12-19.json` / `stars-2026-12-19.json`;2026-08-19 边车为 302★)。因仓库建于 `2026-08-06`(早于 `2026-08-13` 口径线,原名 `Lum1104/dsh-browser` 后迁入 `omdsh-dev`)按口径带 `★*`,但其代码系专供 DSH 打造;插件 `private: true` **未发布 npm**(`README.md:36-37` 明确警告 npm 上同名无作用域 `dsh-browser` 属无关项目)。

![dsh-browser 架构总览](02-dsh-browser.svg)

## 它替谁解决什么问题

希望就在自己日常浏览的 Chrome / Edge / Firefox 侧边栏里直接与 DSH 对话、随时把正在看的页面(含登录态、表单、跨源 iframe 或前端报错)交给模型读取和操作,并且不想给视觉模型烧大量截图 Token 的开发者与知识工作者。传统笨办法是来回切换 DSH Web 窗口与浏览器窗口,手工复制页面正文、DOM 结构或 DevTools Network 请求贴进对话框,或者跑无头自动化脚本时丢失现有登录状态、每步都要靠昂贵的截图 OCR 定位按钮。

这个插件在浏览器侧边栏里塞进完整的 DSH 会话 UI,同时在 DSH 宿主挂载 Token 鉴权 WebSocket 桥与原生 `browser_*` 工具集:模型默认只吃「带编号控件清单的结构化纯文本快照」(`browser_snapshot`),按编号直接点击/输入/快捷键/剪贴板粘贴/上传本地文件,必要时才在人工批准后截视口图或拉起 9 个 Chrome DevTools 调试工具查 CSS、执行页面 JS 和抓网络包。

## 适用面:谁该用、谁别用

- **适合**:已升级至 **DSH `0.3.0-rc.1`**(Desktop 或 CLI `web` Profile)、Node.js `^24.22.3 || >=26.13.1`、使用 Chrome/Edge ≥ 125 或 Firefox ≥ 140、愿意开启开发者模式加载本地未打包扩展(`~/.dsh/browser-extension`)的个人开发者与前端调试者;需要纯文本模型(无视觉能力)也能稳定操作网页的团队。
- **不适合**:停留在 DSH `0.2.x` 或尚未升到 `0.3.0-rc.1` 的环境(插件在 `apply()` 启动即硬校验 `0.3.0-rc.1` Gateway 契约并直接抛错);禁止加载未打包浏览器扩展或禁止开启 `debugger`/`<all_urls>` 权限的企业受管浏览器;把 `dsh web --host 0.0.0.0` 暴露在不可信网络并期望默认零配置安全的多租户场景;以及同一台 DSH 实例需要同时连多个浏览器扩展的场景(单槽位抢占)。
- **前置条件**:先升级 DSH 至 `0.3.0-rc.1` 并备好 Node `^24.22.3 || >=26.13.1` 与 pnpm/Corepack;运行仓库 `scripts/install.sh` 或 `scripts/install.ps1` 构建并注册插件,随后在 `chrome://extensions` / `edge://extensions` 手工加载 `~/.dsh/browser-extension` 并重启 DSH;切勿通过 `npm install dsh-browser` 安装(那是无关包)。

## 业务价值

- **能算清的**:
  - 文本快照省掉视觉模型硬依赖:17 个基础工具全部采用纯文本契约(`TEXT_OUTPUT`),仅在需要看排版时才触发 `browser_screenshot`(且截图二进制存进宿主 `dsh-attachment`,持久化会话只留元数据不膨胀 JSONL,`src/screenshot-tools.ts:5-9,147-158`);
  - 仓库自带配对实测基准(`benchmark/`,2026-08-18,60 次端到端任务,`deepseek-v4-flash`,作者自测):30/30 全通过,平均端到端耗时 **5.32s**、平均工具调用 **3.4 次**(对照 Playwright 基线 6.67s / 4.7 次,自述延迟降约 20%);
  - 打开侧栏不聊不留垃圾会话:`deferSessionCreate` 默认 `true`,首次发消息才真正落盘创建会话(`src/index.ts:80,160-168`);
  - 生态衍生可见:Sync 0009 `delta.py` ③b 捕获 **51 个** `dsh-browser` 候选(48 同名 + 3 描述),人工核验中至少 3 个直接沿用其 `packages/browser/bridge-browser` 子路径分叉(`graydovee/dsh-browser`、`natgurlain/dsh-browser-agent`、`DightEndless/dsh-browser`),其余多为通用命名碰撞(不混算作采纳数)。
- **只是预期**(推断,无第三方实测):侧栏选区引用与跟随标签页即时注入快照能缩短日常查资料和前端排障的上下文搬运时间;Origin 白名单 + DevTools 独立审批能在高频操作中兼顾流畅度与误操作防护。

## 一屏事实

| 项 | 值 |
|---|---|
| 注册表条目 | `omdsh-dev/dsh-browser#packages/browser/bridge-browser`([registry](../../../data/plugins/omdsh-dev__dsh-browser--packages-browser-bridge-browser.yml)),`browser` 类(原 `Lum1104/dsh-browser`,PR `#5767` 迁名) |
| 注册表自述 | 「Chrome 侧边栏扩展,让 DSH 直接操控你的浏览器,无需视觉能力。」 |
| 星标 / 分叉 | **1,250★*** / **102 forks**(2026-12-19 实时快照;2026-08-19 边车 302★;建仓 `2026-08-06`,最近 push `2026-12-15`) |
| npm / 许可 | `@yuxianglin/dsh-bridge-browser` v`0.0.7`,MIT,**`private: true` 未发 npm**(严防误装无关的 unscoped `dsh-browser` 包) |
| 宿主钉版 | `engines.dsh: "^0.3.0-rc.1"`;15 个 `@deepseek-ai/dsh-*` peerDependencies 精确钉死 `0.3.0-rc.1`;`engines.node: "^24.22.3 \|\| >=26.13.1"` |
| 包形态 | `dsh.bundle.patch` 指向 `cordis.patch.yml` + `dsh.client` Web 设置行(`src/client.js` 注入复制桥地址 UI) |
| 代码规模 | 插件 `packages/browser/bridge-browser/src/` **4,942 行**(16 文件,另含 16 个测试文件);配套扩展 `extensions/dsh-browser/src/` **21,259 行**(78 文件) |
| 仓库 commit | `f6785b6b19aadfa3806a78b36af9450e1c287aa0`(2026-12-15,`test(browser): inspect active transitions before reading theme colors`) |
| 证据等级 | ★★★(源码级,2026-12-19) |

## 它到底是什么

**它是一套完整双半体架构:DSH 侧是 4,942 行深度对接 `0.3.0-rc.1` 内部网关与工具注册表的 Cordis 桥插件,浏览器侧是 21,259 行自带对话侧栏、页面快照器、审批引擎与 CDP 调试控制器的 MV3 扩展。**

与只做单向工具转发的简单桥不同,它在一条 WebSocket 连接上复用两条反向通道:
- **Browser → DSH 方向**:扩展侧边栏本身是一个完整的 DSH 客户端(发消息、选会话、贴图、回答 `ask_user_question`、彻底删除会话 JSONL),通过桥上的 `RemoteHostApi`(`src/remote-host-api.ts:133-148`)以 `principal: { kind: 'owner' }` 接入 DSH 的 `typertGateway` 与 `connection` 服务;
- **DSH → Browser 方向**:插件向 `ctx.tools` 注册 **27 个原生工具**(17 个基础文本工具 + 1 个 `browser_screenshot` + 9 个按能力动态挂卸的 CDP DevTools 工具),模型调用时经 WS 发送 `tool.call` 帧到扩展后台,先过扩展侧审批策略,再通过 content script 或 `chrome.debugger` 在受控标签页执行。

## 怎么接进 DSH

- **Bundle Patch**(`packages/browser/bridge-browser/cordis.patch.yml:21-29`):向 `web` Profile 插入 `id: bridge-browser`,透传 `DSH_EXT_TOKEN` 与 `DSH_BROWSER_SESSION_WORKSPACE`(默认 `~/.dsh/browser-sessions`),并设置 `toolTimeoutMs: 90000`、`snapshotMaxChars: 32000`、`maxInteractiveItems: 60`。
- **强依赖 5 项宿主服务**(`src/index.ts:62,140-147`):`inject = ['webServer', 'typertGateway', 'connection', 'tools', 'agents']`。`apply()` 显式检查 `gateway.wireStream.open/failure` 与 `connection.createPeer`,缺失即抛 `dsh 0.3.0-rc.1 is required`,不作向后兼容降级。
- **路由与发现信标**(`src/index.ts:331-357,376-401`):
  - 在宿主 `webServer` 注册 `/ext/bridge`(抢占式 WS 升级)、`/ext/bridge/idle`(空闲才连,已占用返 `4003 bridge occupied`)以及 `auth: 'anonymous'` 的 `GET /ext/bridge-config`;
  - 因 DSH Desktop 使用随机 `--port 0`,当宿主绑定 loopback 时额外启动 `DiscoveryBeacon`(`src/discovery-beacon.ts:102-146`),依次尝试绑定 `127.0.0.1` 的固定端口段 `43189–43198`(`src/protocol.ts:33`),让扩展用有限次探测自动发现当前宿主端口。
- **前端设置行**(`src/client.js:1-61`):注入 `slots` 与 `locale`,在 DSH 通用设置页新增「浏览器桥地址」只读复制行。
- **系统提示词短注入**(`src/index.ts:311-328`):在 `order: 107` 注册一行动态提示词,引导模型优先复用已跟随页快照、需要视觉时调 `browser_screenshot`,且仅当已连接扩展支持 `devTools` 时才提示 `browser_devtools_*` / `browser_console_*` 可用。

## 关键实现

```text
packages/browser/bridge-browser/src/ (4,942 行)        extensions/dsh-browser/src/ (21,259 行)
├── index.ts              (412) 挂载桥/工具/信标/净化   ├── manifest.json             MV3(all_frames content.js + debugger)
├── server.ts             (592) 单槽 WS、鉴权与特权拦截 ├── background/
│   ├── token.ts          (100) 256-bit 0600 原子落盘   │   ├── authorization.ts  (339) 读/写/截图/DevTools 分级审批
│   └── discovery-beacon  (217) 43189-43198 防重绑定    │   ├── devtools-*.ts   (2,467) CDP 元素/CSS/JS/网络抓包
├── tools.ts              (437) 17 个基础文本工具       │   └── tools.ts        (1,585) 标签绑定与工具执行分发
├── screenshot-tools.ts   (175) 截图存附件 + JPEG 降级  ├── content/
├── devtools-tools.ts     (267) 9 个动态 CDP 工具       │   ├── snapshot.ts       (420) 编号控件文本快照
├── remote-host-api.ts  (1,296) TypertGateway 适配器    │   └── privacy.ts         (51) 密码/卡号字段掩码为 ••••
├── browser-context.ts    (102) inbox 无唤醒快照注入    ├── security/
├── session-deferral.ts   (443) 首消息才创建会话        │   ├── untrusted.ts       (26) UUID nonce 不可信围栏
├── session-purge.ts      (169) 独占持久化锁删 JSONL    │   └── trusted-origins.ts(103) tldts 精确/通配 Origin 白名单
└── protocol.ts           (400) Node/浏览器共享零依赖契约 └── panel/App.tsx         (3,495) 侧边栏对话与审批卡片 UI
```

1. **三层工具面与按能力动态注册**(`src/tools.ts:85-103`, `src/screenshot-tools.ts:82-161`, `src/devtools-tools.ts:102-267`, `src/index.ts:285-307`):
   - 17 个基础工具覆盖快照(`delta`/`region`/`frame`/`query`)、点击、React/Vue 兼容输入、按键/组合键、滚动、导航/多标签、剪贴板与 `browser_upload`(宿主先用 `isAbsolute` + `statSync` 校验本地常规文件存在,`src/tools.ts:352-363`);
   - `browser_screenshot` 拿到扩展传来的 base64 后写入 `ctx.get('attachments').saveImages()`,若触发 `IMAGE_TOO_LARGE` 自动以 JPEG quality 80 重试一次(`src/screenshot-tools.ts:135-144`),再经 `projectContent` 把图片 `ContentBlock` 送给多模态模型;
   - 9 个 CDP DevTools 工具(`browser_devtools_elements` / `set_element_style` / `set_element_attribute` / `browser_console_eval` / `browser_console_logs` / `browser_devtools_network` / `list_requests` / `get_request` / `request_body`)仅在已连接扩展于 `hello` 帧声明 `clientCaps.devTools` 时注册,Firefox 连接或扩展断开后立即 `dispose()` 卸载(`src/server.ts:295-297,355,400`)。
2. **传输层安全与「本机 Chrome 免 Token」取舍**(`src/token.ts:25-99`, `src/discovery-beacon.ts:87-94,114,156`, `src/server.ts:46-57,317-340,464-468`):
   - 首次启动生成 256-bit 随机 Hex Token,经临时文件 `0600` 原子 `rename` 落盘 `~/.dsh/ext-bridge-token`,验证使用 `timingSafeEqual`;
   - 信标服务器仅绑 `127.0.0.1`、不发 CORS 头、并校验 `Host` 头只允许 `127.0.0.1`/`localhost`(防 DNS rebinding);
   - WS 握手 5 秒超时(`HELLO_TIMEOUT_MS`),对非 loopback 客户端额外硬拦截 10 个 `PRIVILEGED_METHODS`(`host.pickDirectory`/`host.openPath`/`settings.*`/`credentials.*`,即使带合法 Token 也拒);
   - **关键捷径**:`src/server.ts:327-333` 为实现零配置本地体验,当 `isLoopbackAddress(remoteAddress)` 且 `origin.startsWith('chrome-extension://')` 时**跳过 Token 校验**;而 Firefox 因 `moz-extension://` 使用每安装随机 UUID,连同非 loopback 远端均强制验 Token。
3. **浏览器侧四道内容与操作防线**:
   - **UUID `nonce` 围栏**(`extensions/dsh-browser/src/security/untrusted.ts:11-26`):每次快照用 `crypto.randomUUID()` 包裹 `<UNTRUSTED_PAGE_CONTENT nonce="...">`,防止页面恶意文本伪造闭合标签逃逸,并在预算内截断;
   - **表单隐私掩码**(`extensions/dsh-browser/src/content/privacy.ts:13-51`):在页面侧就把 `input[type=password]`、`autocomplete=cc-*` 以及 `id`/`name`/`aria-label` 命中 `/password|passwd|credit|card|cvv|cvc|secret|pwd/i` 的字段值替换为 `'••••'`,明文不离开页面;
   - **分层审批与 DevTools 隔离**(`extensions/dsh-browser/src/background/authorization.ts:8-74,117-160`, `trusted-origins.ts:48-59`):写操作默认弹侧栏审批,允许通过 `tldts` 校验后加入精确或 `*.domain` Origin 白名单(跨源导航需源与目标双 Origin 均受信任);`browser_screenshot` **始终弹窗**;9 个 `DEVTOOLS_TOOLS` 标记 `devTools: true, canTrust: false`,**绝不读取普通 Origin 白名单**;且 `browser_devtools_get_request` 默认脱敏 `Authorization`/`Cookie`/`Set-Cookie`(`src/devtools-tools.ts:229-236`);
   - **取消撤回审批与独占删会话**:宿主侧工具超时或取消时会立即发送 `tool.cancel` 撤回侧栏未点审批卡(`src/server.ts:225-231`);删会话前先通过 `sessionPersistence.open(id, 'write')` 拿独占写锁并等待 worktree 清理(`src/index.ts:178-244`)。
4. **跟随标签页无唤醒快照注入**(`src/browser-context.ts:33-101`):用户在侧栏勾选「跟随标签页」时,若 Agent 已存活则用新快照替换 `agent.inbox.nextStep` 里未消费的旧快照(不唤醒空闲 Agent),若会话尚处于延迟创建态则暂存在上限 32 条的 `pending` Map,待 `agent/created` 触发时自动刷入。

## 为什么它突出

- **社区早期标杆与 51 个扩散候选源**:建仓于 `2026-08-06`,在 Sync 0009 实测 **1,250★*** / **102 forks**,是 `delta.py` ③b 中拥有 **51 个**扩散候选(48 同名 + 3 描述)的 `browser` 类锚点(含多个直接沿用 `packages/browser/bridge-browser` 路径的社区分叉与增强版)。
- **文本优先 + 纵深安全的完整闭环**:把「编号文本快照 + 随机 `nonce` 边界 + 表单密码掩码 + Origin/DevTools 分级审批 + 附件化截图不膨胀 JSONL + 共享零依赖 `protocol.ts` + 延迟建会话」全部做成带 16 组单元测试的工程样板。
- **自带可复现端到端性能基准**:仓内附带完整 `benchmark/` 套件与对照站点,量化验证了扩展桥接在同模型下的轮次与延迟特征。

## 代价与边界

- **极严的宿主与 Node 钉版成本**:精确钉死 DSH `0.3.0-rc.1`(15 个内部 peer 包)与 Node `^24.22.3 || >=26.13.1`(`package.json:9-10,56-71`),`apply()` 缺 `wireStream`/`createPeer` 直接报错——DSH 每次 rc 变更都可能要求重装升级。
- **本机任意 Chrome 扩展免 Token 风险面**:`src/server.ts:327-333` 只检查 `origin.startsWith('chrome-extension://')` 而**未绑定固定扩展 ID**(因未打包加载时各机器扩展 ID 不固定),理论上本机同一 Chrome 中其他恶意扩展若探测到 `127.0.0.1:43189` 即可免 Token 接入 `/ext/bridge` 并以 `principal: { kind: 'owner' }` 调用非特权网关 RPC(含触发会话与发送 prompt)。
- **未打包扩展 + 全局内容脚本注入**:扩展未上架应用商店,需开发者模式加载 `~/.dsh/browser-extension`,且 `manifest.json:40-53` 对所有 `http://*/*` 与 `https://*/*`(含 `all_frames: true`)静态注入 `content.js` 并申请 `<all_urls>`、`debugger`、`clipboardWrite`、`nativeMessaging` 权限;启用 `browser_devtools_network` 时 Chrome DevTools 不能同时打开在同一标签页(`src/devtools-tools.ts:200`)。
- **单连接抢占模型**:`BridgeServer` 只维护单一 `this.current` 活跃槽位(`src/server.ts:13-15,364-365`),多窗口/多浏览器并发接入默认会顶掉旧连接并使在途工具以 `bridge-closed` 失败(后台连接需走 `/ext/bridge/idle` 避让)。
- **高危工具一经授权能力极大**:`browser_console_eval` 允许在页面上下文执行任意 JS、`browser_devtools_get_request` 支持传 `includeSensitiveHeaders: true` / `includeSensitiveBody: true` 显式读出 `Authorization`/`Cookie`,且 `browser_console_eval` 审批提示刻意隐藏了表达式原文(只显示字符数,`authorization.ts:85-90`),审阅者无法在审批卡片上核对将要执行的 JS 代码。
- **未发 npm 且存在同名陷阱**:`private: true` 只能靠脚本拉源构建安装;且 README 中 `install.sh` 链接仍指向旧名 `Lum1104/dsh-browser`(依赖 GitHub 重定向)。

## 可信度与复现

**读了**:`packages/browser/bridge-browser/` 核心文件(`package.json`、`cordis.patch.yml`、`src/index.ts` 412 行、`src/tools.ts` 437 行、`src/devtools-tools.ts` 267 行、`src/screenshot-tools.ts` 175 行、`src/server.ts` 592 行、`src/token.ts` 100 行、`src/discovery-beacon.ts` 217 行、`src/browser-context.ts` 102 行、`src/protocol.ts` 前 90 行、`src/remote-host-api.ts` 前 160 行、`src/client.js` 前 70 行)、根 `README.md` 与 `LICENSE`、`extensions/dsh-browser/manifest.json`、安全与授权模块(`src/security/{approval,trusted-origins,untrusted}.ts`、`src/content/privacy.ts`、`src/background/authorization.ts` 前 160 行)。**没读**:`remote-host-api.ts` 后 1,136 行全部 RPC 映射、`extensions/dsh-browser/src/panel/App.tsx`(3,495 行)完整前端逻辑、`scripts/install.{sh,ps1}` 与 `benchmark/` 源码。

```bash
git clone --depth 1 https://github.com/omdsh-dev/dsh-browser.git && cd dsh-browser
git rev-parse HEAD                                              # f6785b6b19aadfa3806a78b36af9450e1c287aa0
wc -l packages/browser/bridge-browser/src/*.ts packages/browser/bridge-browser/src/*.js  # 4,942 行
wc -l extensions/dsh-browser/src/**/*.ts extensions/dsh-browser/src/**/*.tsx             # 21,259 行
grep -n "loopbackNoToken" packages/browser/bridge-browser/src/server.ts                  # L327
```

## 待验证

- 扩展的 `manifest.json:55` CSP 放行了 `https://raw.githubusercontent.com`:该外联通道是否仅用于 `panel/updates.ts` 检查更新,拉取结果是否存在任何动态执行或远程配置注入路径。
- `extensions/dsh-browser/src/background/native-host.ts` 申请了 `nativeMessaging` 权限:具体用于哪些操作系统能力(如自卸载或拉起宿主),在未注册 Native Host 时的降级行为。
- `unrestricted access`(无限制访问开关,`authorization.ts:125`)在 UI 中的默认状态与二次确认强度,以及 Firefox 版 `manifest.firefox.json` 裁剪了哪些能力。
- 51 个 `dsh-browser` 扩散候选中除已知 3 个 `bridge-browser` 子路径分叉外,其余同名仓是否存在直接复制 `protocol.ts` 线协议但改名目录的隐性派生。
