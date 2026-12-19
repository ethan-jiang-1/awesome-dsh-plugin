---
kind: card
domain: ui
subcategory: replace-shell
repo: ECNU/EduWork
commit: 2b66dc7cd63e28cd73797d481000cef38ac4f4d2
evidence: 3
status: active
asof: 2026-12-19
npm: none
---

# EduWork — 基于 DSH 的教育发行版:源码适配钉版 + 隐私覆盖层 + 15 子包随包组合

> 证据等级:★★★(源码级;`ECNU/EduWork@2b66dc7cd63e28cd73797d481000cef38ac4f4d2`,2026-12-18;覆盖宿主装配层、Electron 桌面壳、构建审计脚本与核心子包源码)。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 星标 **502★** 为 2026-12-19 live 快照实测(见 [`_data/health.md`](../../_data/health.md)),属主仓(发行版本体);发行版不发统一 npm 包(`npm: none`),注册表以 12 个子包条目分计。

![EduWork 一图总览](03-eduwork.svg)

## 它替谁解决什么问题

高校师生、科研辅助人员与学校 IT 管理员要在同一桌面环境里完成“查文献 → 读讲义/写报告与演示 → 批注追问 → 查发邮件 → 管教学日程”,同时满足机构的两条硬约束:模型配额走**学校统一 OIDC 网关**(不能要求师生各自购买 API Key),且默认禁止公版产品把会话日志、设备埋点或插件清单往外部产品方上报。直接装公版 DSH 时,个人得逐个挑十几个社区插件并手配兼容范围,学校 IT 还得自己删埋点、写账号对接与打包分发。

EduWork 把整条交付链做成**垂直桌面发行版**(Windows x64 / macOS arm64+x64):构建期按 SHA-256 锁定上游 DSH `0.2.2-rc.3` 源码文件做定向改造,运行期用强制补丁层关掉 16 条遥测/账号/反馈入口,内置 15 个教育子包与 28 个产品内部插件,并通过 `audit-eduwork-distribution.mjs` 隔离公版核心与机构定制层(如 `EduWork@ECNU`)。

## 适用面:谁该用、谁别用

- **适合**:高校与科研机构师生(希望开箱即用文献、Studio、批注、侧聊、日历与邮件);需要把统一身份网关(LiteLLM OAuth / 实验性 `oidc-llm`)接入 DSH 且要求可审计隐私边界的学校 IT 团队;想参考“如何基于 DSH 二次发行机构桌面端”的工程团队。
- **不适合**:追上游最新 DSH RC 与全市场尝鲜的个人玩家(桌面基线在 `dsh-host/dsh-compatibility.mjs:33-48` 精确核验 `dshVersion + dshCommit`,当前钉 `0.2.2-rc.3`);不愿部署或配置外部依赖却想用全量能力的人(`dsh-decision` / `dsh-auto-approval` 依赖外部 SystemOne 服务,`dsh-remote-access` 需自托管或机构中继);Linux 日常桌面主力(官方稳定安装包主打 Windows x64 / macOS 15+,Linux AppImage 仅见构建脚本)。
- **前置条件**:从 GitHub Releases 下载平台桌面安装包(不需部署 EduWork 服务端);连机构模型需在 `eduwork.jsonc` 填写学校网关配置;默认关闭的扩展(`auto-approval` / `verymath` / `external-agents`)与默认未启用的 `remote-access` 需在设置中手动启用并配置。

## 业务价值

- **能算清的**:
  - **机构接入与隐私加固落地到代码**:模型登录从“逐人管 Key”收口为 `dsh-oidc` 浏览器 PKCE(S256) 登录 + `refresh_token` 续期;隐私边界不是口头声明,而是 `DSH_TELEMETRY_DISABLED=1`(`dsh-host/product-profile.mjs:193`)+ 16 条运行时覆盖禁令(`dsh-host/distribution-policy.mjs:3-17`)+ 源码期剔除 `installPlatformSessionPublisher`(`dsh-host/prepare-native.mjs:55,72-77`)。
  - **一次装齐教育组合**:随包提供 `packages/` 下 **15 个子包**(12 个已入册、3 个仓内未入册)+ `dsh-plugins/` 下 **28 个产品内建插件** + 11 个随包技能;每个扩展可单独启停且保留数据。
  - **活跃度与声量**:主仓 **502★**(2026-12-19 实测,pushed `2026-12-18`),`updates/macos/stable.xml` 发布至 `v0.4.15`,全仓核心目录(Host/Electron/Go 更新器/15 子包)共 **789 个源码文件**。
- **只是预期**(推断):统一科研工作台对教学/写作环节的整体提效;机构私有版基于 `core.lock.json` 长期低成本同步上游的维护收益——均无第三方实测数据。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | 注册表收 **12 个子包**:`ECNU/EduWork#dsh-*`(annotation / auto-approval / decision / knowledge-studio / literature / mail / memory / message-edit / oidc / remote-access / side-chat / verymath),跨 **9 个官方类目**(tools 3、session 2、ui/security/docs/memory/identity/remote/workflow 各 1);仓内 `packages/` 实际共 **15 个子包**(另含 `dsh-academic-calendar` / `dsh-desktop-pet` / `dsh-external-agents`) |
| 自述 | 「基于 DSH 的教育发行版。机构接入 · 资料创作 · 插件与技能」 |
| 星标 | **502★**(2026-12-19 live 快照实测,主仓);`npm: none`(桌面发行版走 GitHub Releases,各子包在仓内以独立 npm 包形态维护) |
| 扩散 | **0**(0009 `delta.py` ③b 无 EduWork 第三方扩散候选) |
| 仓库 commit | `2b66dc7cd63e28cd73797d481000cef38ac4f4d2`(2026-12-18,`fix(about): support edition release notes for the running version (#505)`);桌面稳定流 `v0.4.15`(`updates/macos/stable.xml`) |
| 版本钉 | `config/desktop-build.json:3-4` 指向 `third_party/dsh/candidate-v0.2.2-rc.3/LOCK.json`,精确钉死 `DSH 0.2.2-rc.3` @ commit `38a6a5c965aa99ab525161efb7cc5cf1fe62fced` + Node `24.22.1` |
| 许可 | 根仓 **MulanPSL-2.0**;子包按各自 `package.json` 区分(`MulanPSL-2.0 AND MIT` / `MulanPSL-2.0` / `MIT` / `LICENSING.md`) |
| 规模 | `dsh-host/`(36 文件)、`dsh-electron/`(75 源码文件)、`dsh-desktop/`(Go 更新器/启动器/凭据库)、`dsh-plugins/`(28 个内建插件)、`packages/`(15 个子包);核心源码共 789 文件 |

## 它到底是什么

**它不是单个插件,而是一套“源码受控适配 + 强制隐私覆盖 + 机构发行边界”的 DSH 垂直桌面发行版。** 代码分成四层:

1. **受控上游适配层(`dsh-host/`)**:不直接 fork 整棵 DSH 仓库,而是用 `upstream-inputs-pinned-source.json` 按 SHA-256 锁定上游 11 个 Host 源码文件与 35 个 Electron 桌面文件,在构建期做精确字符串锚点替换(`dsh-host/prepare-native.mjs:14-17,107-110`),一旦上游文件哈希漂移立即中断构建。
2. **双栈原生壳(`dsh-electron/` + `dsh-desktop/`)**:Electron 主壳复用上游桌面原语(`dsh-electron/src/native-desktop.mjs:1-45`),并在入口先截流 Playwright/Remotion 浏览器自动化模式(`dsh-electron/src/desktop-main.mjs:1-8`);Windows 便携安装、增量更新、安装锁与本地安全凭据库另由 Go 编写(`dsh-desktop/cmd/eduwork-{updater,extract,launch}`,`dsh-desktop/internal/nativevault/`)。
3. **15 子包 + 28 产品内建插件(`packages/` + `dsh-plugins/`)**:`config/distributions/generic.json:16-290` 声明公版装配清单(6 个外部锁定核心包 + 18 个核心内建插件 + 11 个随包技能 + 覆盖补丁),`dsh-plugins/client-ui-extensions/lib/catalog.js:3-41` 管理 9 个可独立开关的教育扩展。
4. **公版/机构版物理审计层(`scripts/audit-eduwork-distribution.mjs`)**:用 CI 脚本校验 `source-receipt.json` 文件集哈希,阻止机构插件名、校内域名(`chat.ecnu.edu.cn` 等)、真实 OIDC `clientId`、私网 IP 与密钥进入公版核心(`audit-eduwork-distribution.mjs:16-18,54-82,182-195`)。

## 怎么接进 DSH

它采取**“带着钉版 DSH 运行时发整包”**的反向装配模式,同时让 12 个子包以标准 DSH 插件形态反向供给上游生态:

- **桌面装配与隔离**:`dsh-host/product-profile.mjs:48-96` 强制 `product` 与 `home` 目录互相不可嵌套(`:54`),通过 `qualifiedDesktopBaseline(identity)` 核验 `dshVersion + dshCommit` 双精确匹配(`:55-59`,`dsh-compatibility.mjs:45-48`),并在数据目录写入 `.eduwork-desktop-home.json` 绑定 `shell + distribution` 防止多发行版串目录(`:86-94`)。
- **原生 profile 生成**:`product-profile.mjs:176-188` 调用 `writeNativeProfile`,将官方 4 套预设(`standard/ptc/minimal/cordis`)中的技能提供方替换为 `@chatecnu-work/dsh-skill-control-native` 并扩展 Office 工具的 `activationSkills` 别名(`dsh-host/native-profile.mjs:13-32`),再叠加组合补丁、并发上限(`maxConcurrentRequests: 3`、`maxActiveSubagents: 2`,`:185-186`)与本地凭据服务替换(`credentials` 禁用并插入 `@chatecnu-work/dsh-credentials-native`,`:166-172`)。
- **隐私覆盖层注入**:`prepare-native.mjs:63,129` 在改造上游 `desktop-host/src/index.ts` 时把 `runProfile` 的 `patchFiles` 指向 `distribution-policy.patch.json`,该补丁在用户偏好之后强制生效,禁用 `dsh-host/distribution-policy.mjs:3-15` 列出的 16 个条目;同时 `product-profile.mjs:193` 注入 `DSH_TELEMETRY_DISABLED: '1'`,且 `prepare-native.mjs:37-43` 对宿主 stdout/stderr 与致命诊断做脱敏(`bindRedactedLog` / `redactHostDiagnostic`)。
- **子包独立复用边界**:`packages/dsh-*/` 各自具备 `package.json` 与 `cordis.patch.yml`,按各自 peer 范围(`rebuiltDshPeerRange` 在 `dsh-compatibility.mjs:7` 为 `>=0.2.0-rc.2 <0.3.0-0 || >=0.2.2-rc.1 <0.2.3-0`)可被其他 DSH 应用单独消费。注册表未收的 3 个仓内子包(`dsh-academic-calendar`、`dsh-desktop-pet`、`dsh-external-agents`)与 README 随包表一一对应,解开了此前“清单漂移”的疑问。

## 关键实现

| 模块 | 关键源码路径与行号 | 机制要点 |
|---|---|---|
| 隐私加固覆盖层 | `dsh-host/distribution-policy.mjs:3-17`; `dsh-host/prepare-native.mjs:37-43,55,63,72-77,129`; `dsh-host/product-profile.mjs:193` | 双层落位:① 构建期剥离 `installPlatformSessionPublisher` 并把 `distribution-policy.patch.json` 注入 `runProfile.patchFiles` 强制禁用 16 条遥测/会话日志/插件清单/官方账号/反馈项;② 运行期设 `DSH_TELEMETRY_DISABLED=1` 与脱敏日志流。代码明确注记「模型请求头不变」(`distribution-policy.mjs:2`) |
| 机构 OIDC 网关 | `packages/dsh-oidc/src/host/index.js:9-10,112-132`; `desktop-oidc.js:47-71,117-145`; `oidc.js:248-252,287-288,382-387,488-514`; `gateway-protocol.js:3-5`; `gateway-backend.js:55-160` | `OidcAccountService` 保持 `authorizedFetch` 与 `identityToken` 仅限 Host 内部(不经 Typert `Remote` 暴露给渲染进程);桌面端起临时 `127.0.0.1` 独占回调端口(10 分钟 TTL,严格校验 Host/Origin/state);强制 PKCE `S256`、JWKS `RS256+kid` 验签与 `refresh_token` 续期;支持 LiteLLM OAuth 与实验性 `oidc-llm-draft-0.1`(显式开启后者时拒绝回退);账号切换时通过 `AbortController` 立即中止在途模型请求 |
| E2EE 远程访问 | `packages/dsh-remote-access/src/plugin.ts:88-103,144-160`; `protocol/noise.ts:1-60`; `protocol/auth.ts:2-77`; `gate/gate.ts:20-74`; `relay/relay.ts:1-35` | `Noise_IK_25519_ChaChaPoly_BLAKE2b` 端到端加密(`NONCE_LIMIT = 2^32`);Host 静态公钥放配对链接 `#fragment`(浏览器不发给中继);远程设备用 WebCrypto 不可导出 ECDSA P-256 私钥签名握手哈希并派生 6 位确认码;中继只盲转密文 WebSocket(按访问密钥或 `dsh-oidc` ID Token 准入);`gate.ts:20-74` 用严格 RPC 白名单屏蔽桌面控制、工作区增删、设置/凭据/插件管理与终端执行;插件虽随包加载但默认 `enabled: false` |
| 自动审批引擎 | `packages/dsh-auto-approval/src/index.js:9-24,52-87,160-220`; `review.js:13,221-232` | 默认关闭(`catalog.js:8`、`index.js:11`);前置拦截 `tools/pre-execute` 与 `approval/request`,跳过子代理(`:55`)与超 16,000 字符命令(`:24,186`),用户拒绝后至下次用户输入前不再自动审查(`:48-50,187`);调用 `@eduwork/dsh-decision/core` 打分(`THRESHOLDS = { flagged: 0.7, other: 0.5 }`),审查期间目录变更/超时/未就绪/连续 3 次失败(熔断 5 分钟)均回退人工确认 |
| 邮件只读与发信闸 | `packages/dsh-mail/src/host/mail-client.js:153,454,490`; `permission.js:11-46` | IMAP 查信锁定邮箱一律传 `{ readOnly: true }`,不改已读状态;SMTP 发信接 DSH 原生权限瀑布(非 `danger-full-access` 一律 `ask`,且叠加独立 `sendEnabled` 开关);附件保存检查 `sandboxPolicy.workspaceRoot` 包含关系 |
| 消息编辑分叉 | `packages/dsh-message-edit/src/index.js:13-48` | `MessageEditService` 在 Host 内将原会话附件流直接重挂载为分叉新会话的上传回执(浏览器不下载重传),并由 Typert `Remote` 同时校验源/目标两个会话的访问权 |
| 发行包裁剪与审计 | `scripts/omit-runtime-packages.mjs:6-20,56-123`; `scripts/audit-eduwork-distribution.mjs:51-82,154-218` | 打包期按依赖闭包裁掉 6 个上游测试/构建包与 `@napi-rs/canvas` / `@rspack/*` 边;审计脚本校验 `source-receipt.json` 文件集哈希与机构边界隔离 |

## 为什么它突出

- **发行工艺透明可验证**:在注册表 16,390 条里,它是首个把“上游钉版哈希锁 + 隐私覆盖补丁 + 公版/机构版边界审计 + 端到端加密中继 + 机构 OIDC”全部以可复核源码落盘的教育垂直发行版。
- **隐私承诺经源码实证**:不同于停留在 README 声明的发行壳,它的 16 项遥测/反馈禁用、上游账号发布器移除、诊断日志脱敏与 OIDC 令牌 Host 隔离均有精确代码行与单测(`dsh-host/test/native-020.test.mjs`)背书。
- **高频迭代与高校 org 背书**:华东师范大学 org 维护,主仓 **502★**(2026-12-19 实测,pushed `2026-12-18`),发布流至 `v0.4.15`,并配套 `EduWork@ECNU` 机构发行实践仓与 `source-receipt.json` 审计清单。

## 代价与边界

- **精确钉版导致整包跟进成本高**:`dsh-host/dsh-compatibility.mjs:33-48` 与 `upstream-inputs-pinned-source.json` 用 SHA-256 锁定了 11 个 Host 文件 + 35 个 Electron 文件及精确 `dshCommit`(`38a6a5c9…`)。上游一改锚点字符串就构建失败,用户无法自行升级内嵌 DSH,必须等 EduWork 发新整包。
- **隐私加固不覆盖模型调用载荷与外部工具**:`distribution-policy.mjs:2` 明确不改动模型请求头;正常对话与工具调用仍按所选模型/网关/DBLP/arXiv/IMAP/SMTP/SystemOne 发送任务所需数据。
- **高阶扩展仍需外部基础设施**:`dsh-decision` 与 `dsh-auto-approval` 强依赖外部 SystemOne 服务;`dsh-remote-access` 需自托管或机构部署中继服务;`dsh-verymath` 与 `dsh-external-agents` 默认关闭(`catalog.js:12,36`),开箱体验不等于全量 15 子包同时生效。
- **注册表视图与整包视图存在口径差**:awesome-dsh-plugin 仅登记 12 个子包,另有 3 个仓内子包(`dsh-academic-calendar`/`dsh-desktop-pet`/`dsh-external-agents`)与 28 个产品内建插件(`dsh-plugins/`)只在完整桌面包里齐备;单装某个子包无法获得隐私覆盖层与桌面壳体验。
- **平台与依赖约束**:macOS Sparkle 更新流要求 `macOS 15.0+`(`updates/macos/stable.xml`);内嵌 Node 24.22.1;部分成果技能(图像/云语音)仍需用户自配媒体提供方(`generic.json:40` 默认 `providers: []`)。

## 可信度与复现

- **读了**:`config/{assembly.eduwork.json,desktop-build.json,distributions/generic.json}`、`third_party/dsh/candidate-v0.2.2-rc.3/LOCK.json`、`dsh-host/{distribution-policy.mjs,dsh-compatibility.mjs,prepare-native.mjs,product-profile.mjs,native-profile.mjs,upstream-inputs-pinned-source.json}`、`dsh-electron/{src/desktop-main.mjs,src/native-desktop.mjs,src/bootstrap-profile.mjs,upstream-inputs-pinned-source.json}`、`dsh-plugins/client-ui-extensions/lib/catalog.js`、`scripts/{audit-eduwork-distribution.mjs,omit-runtime-packages.mjs,optional-product-bundles.mjs}`、`packages/dsh-oidc/src/host/{index.js,desktop-oidc.js,oidc.js,gateway-backend.js,gateway-protocol.js}`、`packages/dsh-remote-access/src/{plugin.ts,protocol/noise.ts,protocol/auth.ts,gate/gate.ts,relay/relay.ts}`、`packages/dsh-auto-approval/src/{index.js,review.js}`、`packages/dsh-mail/src/host/{mail-client.js,permission.js}`、`packages/dsh-message-edit/src/index.js`、`updates/macos/stable.xml` 及 15 个子包 `package.json`。
- **没读**:`dsh-knowledge-studio` / `dsh-literature` / `dsh-verymath` / `dsh-side-chat` / `dsh-memory` 的完整业务实现、Go 更新器 `dsh-desktop/internal/` 全文、`EduWork@ECNU` 机构仓与构建后的二进制安装包。

```sh
git clone --depth 1 https://github.com/ECNU/EduWork.git /tmp/eduwork
git -C /tmp/eduwork rev-parse HEAD                                # 2b66dc7cd63e28cd73797d481000cef38ac4f4d2
cat /tmp/eduwork/third_party/dsh/candidate-v0.2.2-rc.3/LOCK.json  # DSH 0.2.2-rc.3 @ 38a6a5c9…
cat /tmp/eduwork/dsh-host/distribution-policy.mjs                 # 16 条禁用清单
ls /tmp/eduwork/packages/ | wc -l                                 # 15 个子包
ls data/plugins/ | grep -c '^ECNU__EduWork'                       # 12 个注册表子包条目
```

## 待验证

1. **真实桌面构建与运行实测**:本次仅做静态源码审计,未在 Windows/macOS 实跑 `prepare-native.mjs` 与 Electron 安装包,未抓包实证运行期零上游遥测外发。
2. **公版与机构版实机升级迁移**:`dsh-desktop/` Go 便携版增量更新与 `settings-migration.mjs` 的跨版本恢复路径未在真实旧数据目录上实测。
3. **其余内容型子包深读**:`dsh-knowledge-studio`(含 Python/Office/Remotion 成果服务)与 `dsh-memory`(SQLite 路由)的具体权限与资源占用尚未逐文件审计。
4. **上游 0.2.2-rc.3 之后的版本演进窗口**:当上游 DSH 升级至 `0.3.x` 时,46 个 SHA-256 锁定文件的适配维护成本需随后续 release 观察。
