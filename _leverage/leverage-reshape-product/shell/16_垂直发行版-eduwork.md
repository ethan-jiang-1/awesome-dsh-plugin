---
title: "垂直发行版 · EduWork"
domain: reshape-product
kind: sample
positioning: "`ECNU/EduWork@2b66dc7`：高校级 DSH 垂直桌面发行版，以 16 项后置隐私禁行层、OIDC 网关、12 子包与 Ed25519 内容更新重构产品。"
takeaway: "把隐私关停做成位于用户配置之后的 patchFiles 覆写层；部署默认写进用户层之下的生成式 bundle 并做 3-way rebase；软件更新与 Ed25519 签名内容更新分离。"
read_when: "要做机构/行业垂直 DSH 发行版；或要设计强制隐私加固、OIDC 统一网关与可升级默认配置。"
status: observed
updated: 2026-12-19
---
# 垂直发行版 · EduWork:把 DSH 装成面向高校的受控桌面产品

> **研究范围**：直接只读复核本地克隆仓库 `ECNU/EduWork` 固定提交 [`2b66dc7`](https://github.com/ECNU/EduWork/commit/2b66dc7cd63e28cd73797d481000cef38ac4f4d2)（2026-12-18 +0800），交叉核对 Sync 0009 注册表 12 个子包与 `0.3.0-rc.4` 基线；详见[`08 源码复核`](./_证据/08_垂直发行版-eduwork-源码复核.md)。源码、配置与 135 个测试定义已核，未执行构建与运行（无 `[RUN]`）。
> **类**:`1` 壳与工作台 · **层**:2（桌面发行版）+ 3（品牌与 Studio 槽位）+ 4（机构 OIDC 身份）+ 5（默认并发/技能/隐私策略）+ 6（离线新手引导）+ 7（签名内容与软件双更新） · **★ 502**（2026-12-19 实时，pushed `2026-12-18`；**满足 shell 门槛 ★ ≥ 100**）
> **一句话**：生态首个成体系的**机构级垂直桌面发行版**——不是把几个教育插件打个包，而是以固定 SHA-256 锚点装配完整桌面运行时，用“位于用户层之上的 16 项隐私禁行 patch + 位于用户层之下的生成式默认 bundle + 3-way rebase + 机构 OIDC 模型网关 + Ed25519 签名内容更新”把 DSH 改造成高校 IT 可验收、可再衍生（`EduWork-ECNU`）的发行平台。
> **借鉴价值**：**① 隐私加固不能只靠环境变量或默认关闭——通过 `runProfile.patchFiles` 把 16 项遥测/账号/反馈条目叠在用户配置之后，确保启动与重载均不可被意外重开；② 部署默认与用户偏好解耦：把发行默认值写成位于用户 `cordis.patch.yml` 之下的 `@eduwork/generated-profile` bundle，升级时用 3-way rebase + journal 推进默认且不覆盖用户改动；③ 机构 OIDC 网关采用临时 127.0.0.1 独占回调服 + 生命周期感知提前续期 + 账号切换立即 abort 在飞流式请求；④ 拆开“软件二进制更新”与“Ed25519 签名配置/Skills 内容更新”，使机构无需重编安装包即可下发校历、模型目录与技能。**

> **样本档案**
> **repo**:[`ECNU/EduWork`](https://github.com/ECNU/EduWork) · **许可**:`MulanPSL-2.0`（历史 MIT 边界见 `LICENSING.md`） · **平台**:Windows x64 / macOS 15+（arm64 & x64）
> **目录条目**:注册表 Sync 0009 收录 **12 个子包跨 9 个官方类目**（`data/plugins/ECNU__EduWork--packages-dsh-*.yml`：`tools`×3 / `session`×2 / `ui` / `security` / `docs` / `memory` / `identity` / `remote` / `workflow` 各 1）；仓库 `packages/` 实含 15 包 + `dsh-plugins/` 28 个发行内建插件
> **装法**:从 [GitHub Releases](https://github.com/ECNU/EduWork/releases/latest) 下载平台桌面包（主发行版不走 `dsh plugin add`；12 个子包可独立按各自兼容范围装入公版 DSH）
> **证据链**：固定提交 `2b66dc7` 的一手源码逐模块复核见[`08 源码复核`](./_证据/08_垂直发行版-eduwork-源码复核.md)。同为垂直发行版的商业对照见 [`BACKLOG`](../BACKLOG.md) 中的 `omnimux-ai/omnimux-client`（电商视频工作室）。

---

## 它想干什么 · 为什么值得借鉴

**意图。** 高校师生和机构 IT 无法直接把公版 DSH 推给全校：每个人自己买 API Key 不现实、官方产品埋点/会话日志/反馈上传过不了机构合规审查、师生也配不动文献/批注/邮件/Studio/记忆十几个插件的兼容组合。EduWork 的交付单位是**一套受控的桌面发行版 + 可被机构继承的发行骨架**：普通用户下载安装包开箱即用，学校 IT 只需改 `eduwork.jsonc` 接 LiteLLM OAuth / `oidc-llm` 网关，或通过 `core.lock.json` + `edition/distribution.json`（`coreBase`）衍生校版（如 `EduWork-ECNU`），无需维护第二套 UI、桌面壳或更新器。

**意义。** 在它之前，本册 `shell/` 桶只有通用终端壳（`dsh-TUI`、`seektty`）和通用桌面包装器（`dsh-desktop`、`windowos`、`tauriapp`）。EduWork 证明了 DSH 的第三种宿主产品形态——**垂直行业发行版**，并且把发行版最棘手的四道工程题做到了源码级闭环：① 如何保证隐私关停在重载和用户编辑后依然成立；② 如何在升级发行版默认值时不覆盖用户已改过的设置；③ 如何用同一份核心代码派生多个机构版；④ 如何在不发新安装包的前提下安全推送机构配置与技能。

**用户价值。** 装之前，师生要各自折腾 Node/pnpm、API Key 和十几个教育插件；装之后，下载即得对话 + Knowledge Studio + 选段批注 + 侧聊 + 文献检索（DBLP/arXiv/BibTeX）+ 本地记忆 + 邮件/日历，批注/侧聊/文献/邮件/远程访问/外部智能体可在扩展页单独启停且关闭保留数据，学校账号走浏览器 OIDC 一次登录自动发现模型与续期。代价由发行维护者承担：当前钉死 `DSH 0.2.2-rc.3`（对 12 个上游文件做 SHA-256 精确锚定替换），上游升级到 `0.3.0-rc.4` 必须整体跟进验证；公版用户也失去“随时追最新 DSH RC 与全市场任意插件”的自由度。

**表达（界面与交互）。** 第一屏有可离线阅读的新手引导（应用菜单随时重开），关闭窗口默认收起托盘；桌面配色与产品名通过 `eduwork.jsonc` 定制（`ecnu-liwa` 红 / `dsh` 蓝），并发请求默认限 3、子代理默认限 2，保护机构网关配额不被单个会话打满。配置文件顶部明确禁止填写密码/API Key/Token（仅放公开接入信息与凭据引用），所有错误提示指出具体配置文件路径。

## 0. 一页速览(想抄的人只看这 20 行)

| 问题 | 它的答案 | 支撑 |
|---|---|---|
| 隐私加固真靠什么 | **不是只靠环境变量**：`distribution-policy.mjs` 冻结 **16 个条目 ID**（遥测/日志/清单/官方反馈/官方账号等），构建成 `distribution-policy.patch.json` 塞入 `runProfile.patchFiles`，在用户配置**之后**强制应用（启动与重载均生效） | `[SRC-TARGET]` `dsh-host/distribution-policy.mjs:3-17`、`prepare-native.mjs:63,129`；`[TEST]` `native-020.test.mjs:55-67` |
| 日志与进程边界 | Host stdout/stderr 经 `redacted-log.mjs` 整行脱敏 `[?&]token=`，超 16,384 字符整行丢弃；启动子进程删除 `ELECTRON_RUN_AS_NODE` 防污染外部编辑器 | `[SRC-TARGET]` `dsh-host/redacted-log.mjs:3-23`、`prepare-native.mjs:30-31` |
| 数据目录与 profile 名 | 程序目录与数据目录强制互斥（`assertSeparateRoots`）；`home` 放 `dataRoot/dsh`，写 `.eduwork-desktop-home.json` 归属锁防不同发行版/壳混用；原生 profile 名 **`desktop-017`**（与旧 `desktop` 并存回退） | `[SRC-TARGET]` `desktop-paths.mjs:5-61`、`product-profile.mjs:54,86-97` |
| 发行默认如何不盖用户配置 | 把部署默认值写成普通 bundle `@eduwork/generated-profile` 放用户 `cordis.patch.yml` **之下**；升级时跑递归 3-way `rebaseNativeConfig` + `.eduwork-profile-update.json` journal 防中断半写 | `[SRC-TARGET]` `dsh-host/native-profile.mjs:131-164,283-310` |
| 用户先装的同名包冲突怎么办 | `shadowingInstalls` 识别用户先前从 npm 装过、现已随发行版自带的同版/旧版包，清理链接与 lockfile 条目以免遮蔽发行版；若用户装了更新版或 git/path/tarball 源则保留 | `[SRC-TARGET]` `dsh-host/native-profile.mjs:221-281` |
| 机构 OIDC 怎么接模型 | `dsh-oidc` 支持 LiteLLM OAuth + 实验性 `oidc-llm`；桌面端按需起临时 `127.0.0.1` 独占回调服（10s 超时、32 流上限）；按 `min(30m, expiresIn/2)` 提前续期；账号切换经 `accountEpoch` 立即 abort 在飞流式请求 | `[SRC-TARGET]` `packages/dsh-oidc/src/host/{desktop-oidc,oidc,gateway-backend,token-lifetime}.js` |
| 怎么推机构配置与技能 | `content-update-protocol.mjs` 将配置/Skills 更新与软件升级拆开：HTTPS 无凭据 + 强制 **Ed25519** 验签 + 16 MiB/SHA-256 + `minClient`/`dsh`/`capabilities` 门禁 + 配置/技能分源路径互斥 | `[SRC-TARGET]` `dsh-host/content-update-protocol.mjs:4-120` |
| 怎么派生学校专属版 | 机构仓用 `core.lock.json` 锁公版提交，经 `edition/distribution.json` 的 `coreBase` 追加 `edition/plugins/` 与 `edition/skills/`，不 fork UI/壳/更新器 | `[DOC]` `docs/EDITIONS.md:1-35` |
| 上游怎么钉版 | `config/desktop-build.json` 锁 `DSH 0.2.2-rc.3`（`38a6a5c9`），`prepare-native.mjs` 对 12 个上游文件校验 SHA-256 并以单点精确替换注入改造，锚点变化即构建期报错 | `[SRC-TARGET]` `prepare-native.mjs:14-17,105-111`、`upstream-inputs-pinned-source.json` |

---

## 1. 它在产品里的位置

在 `shell/` 桶现有的四条路线（复用 `web` / 自有 DSH_HOME + `web` / 换终端屏 / 内置运行时）之外，EduWork 跑出了第五条路线：**受控垂直发行版（Pinned Runtime + Policy Overlay + Edition Inheritance）**。

| 对比维度 | [`11_桌面应用-dsh-desktop`](./11_桌面应用-dsh-desktop.md) | 本卡 `16_垂直发行版-eduwork` |
|---|---|---|
| 面向群体 | 通用个人桌面用户 | 高校/科研机构师生 + 机构 IT |
| 上游改造方式 | 36 个 `patch-package` 补丁改 `node_modules` | 校验 12 个上游文件 SHA-256 后编译期单点注入 + `distribution-policy.patch.json` |
| 隐私与遥测控制 | 沿用上游默认 | 16 项硬禁行覆盖层叠在用户配置之上 + 日志 token 脱敏 + 配置防漏 clientId 审计 |
| 模型接入与更新 | 个人 API Key + 软件双通道更新 | 个人 Key + 机构 OIDC 网关 + 软件更新与 **Ed25519 签名内容更新**解耦 |
| 生态关系 | `off-registry` 整包发行 | 整包发行，同时将 **12 个标准子包跨 9 类**反哺进注册表供公版 DSH 复用 |

---

## 2. 机制(可照抄的部分)

### 2.1 三层配置夹心：部署默认 < 用户偏好 < 发行隐私策略

EduWork 最值得整套搬走的，是它把 DSH 的 patch 叠加顺序做成了**三层职责清晰的夹心**：

```text
底层：@eduwork/generated-profile/cordis.patch.yml   ← 发行部署默认值（升级时 3-way rebase）
中层：<home>/profiles/desktop-017/cordis.patch.yml  ← 用户个人设置（Settings/configEditor 独占）
顶层：desktop-host/lib/distribution-policy.patch.json ← 16 项隐私/账号/反馈硬禁行（runProfile.patchFiles 后置强制）
```

这样做同时解决了两个发行版死结：① 升级发行版时，底层默认演进不会粗暴覆盖用户在 Settings 里改过的值（靠 `rebaseNativeConfig` 比对 `previous/next/saved` + 崩溃可续 journal）；② 组织合规要求的遥测与官方账号禁行永远处于顶层，即使用户或第三方插件把对应条目写回 `disabled: false`，重载后仍被顶层强制关停。

### 2.2 机构 OIDC 网关的“并发与身份切换安全”

很多桌面 OIDC 集成只做“拿到 token 存下来”，EduWork 的 `packages/dsh-oidc/src/host/` 补齐了三条生产级护栏：
1. **短命临时回调服**：只在点击登录时绑定 `127.0.0.1` 独占端口，设 10s header/request 超时、32 header 上限、32 并发流上限，完成或超时立即 `closeAllConnections`；
2. **生命周期感知续期**：不用固定 30 分钟硬阈值（短命 token 会死循环刷新），改用 `min(30m, expiresIn / 2)`；
3. **跨流身份隔离**：`createGatewayScope` 把 `accountEpoch` 与 `gatewayRevisions` 挂进 `ReadableStream` 的每次 `pull` 检查，用户一旦登出或切换机构，所有在飞流式模型响应立即 abort，杜绝旧账号响应串进新账号上下文。

### 2.3 Ed25519 签名内容更新：让机构 IT 不用发安装包

高校每学期换校历、换校内模型清单或更新教学技能，若全靠发新版 Electron 安装包代价极高。`content-update-protocol.mjs` 把 `configuration` 与 `skills` 独立成 Ed25519 签名内容源：强制无凭据 HTTPS、拒绝路径穿越与两源子路径重叠、验完签名再检查 `minClient`/`maxClientExclusive`/`dsh`/`capabilities`/`platforms` 才落地，不匹配直接拒绝而不是塞入半兼容技能。

---

## 3. 体验

- **开箱路径**：下载 Windows `setup.zip`/便携 ZIP 或 macOS arm64/x64 DMG → 打开即见离线新手引导 → 选本地文件夹当工作区 → 可立即用个人 API Key 或配置机构 `eduwork.jsonc` 浏览器 OIDC 登录。
- **可控扩展与低门槛排错**：预装插件可在「插件 → EduWork 扩展」单独启停（关闭保留配置与数据）；`dsh-verymath`、`dsh-remote-access`、`dsh-external-agents`、`dsh-auto-approval` 默认关闭降低首屏噪音；诊断 ZIP / Session log 导出明确由用户决定是否分享、绝不自动上传。

---

## 4. 证据与边界

| 口径 | 值 / 说明 |
|---|---|
| ★（2026-12-19 实时） | **502★**（pushed `2026-12-18`；2026-12-05 476★ / 60 forks），主仓级星标 |
| 注册表收录 | Sync 0009（`edb224dca`）收 **12 子包跨 9 类**；仓库 `packages/` 实含 15 包 + `dsh-plugins/` 28 内建插件 |
| 宿主钉版与测试 | 锁 `DSH 0.2.2-rc.3`（`38a6a5c9`）；135 测试文件 + 12 CI 工作流（本次只读源码，无 `[RUN]`） |
| **已知边界** | ① `distribution-policy` 仅关 DSH 自身遥测/账号/反馈，**不匿名化**正常模型/搜索/邮件 API 请求；② 钉版 `0.2.2-rc.3` 滞后于上游 `0.3.0-rc.4`，升大版本须重验 12 个 SHA-256 锚点；③ 注册表 12 包与 README 随包列表存在 3 包镜像差异（日历/桌宠/外部智能体未入册）；④ 仅支持 Windows x64 与 macOS 15+（无正式 Linux 安装包） |

---

## 5. 可迁移洞察

| 触发问题 | 可迁移洞察 | 机制依据 | 为什么有效 / 代价 | 移植时改什么 | 成立边界 | 抄错后果 |
|---|---|---|---|---|---|---|
| 机构发行版需要不可绕过的隐私/遥测禁行 | 把合规禁用条目做成后置 `patchFiles` 覆盖层（叠加在 profile/home 用户配置之后），同时配环境变量与 stdout/stderr token 整行脱敏。 | `[SRC-TARGET]` `2b66dc7` `distribution-policy.mjs:3-17`、`prepare-native.mjs:63,129`、`redacted-log.mjs:3-23`；`[TEST]` `native-020.test.mjs:55-67`。 | 启动与重载后均不会被用户层或插件层悄悄重开；代价是上游新增遥测 entry ID 时必须同步扩充冻结名单。 | 列出目标宿主版本的全部遥测/账号/反馈 entry ID，并把“重载后仍 disabled”写入自动化测试。 | 不改变正常模型/工具 API 的出站载荷；上游改 entry ID 会使对应禁行失效；本轮无 `[RUN]`。 | 仅改默认配置或 env → 用户或第三方插件覆盖配置后遥测静默复活。 |
| 升级发行版默认值会覆盖用户个人偏好 | 把发行默认写进位于用户 `cordis.patch.yml` 之下的普通 bundle，升级时对 `previous/next/saved` 做 3-way rebase 并用 journal 保护中断续写。 | `[SRC-TARGET]` `native-profile.mjs:131-164,283-310`（`@eduwork/generated-profile` + `rebaseNativeConfig` + `.eduwork-profile-update.json`）。 | 继承默认值能随版本演进，用户定制项不丢，中断不留半写；代价是维护 rebase 逻辑与防原型污染校验。 | 明确哪些字段归用户 Settings 持久化、哪些归发行默认，并写中断恢复测试。 | 若外部进程在中断期间改动了 profile 文件，journal 会安全中止报错而非强覆盖。 | 直接覆盖 `cordis.patch.yml` → 每次更新洗掉用户设置；完全不更新 → 老用户永远卡在旧默认。 |
| 发行版新预装的插件与用户旧装副本冲突 | 仅清理从 npm registry 安装且版本号 ≤ 发行版自带版本的 profile 副本（同步更新 lockfile），保留用户显式装的更新版或 git/path/tarball 源。 | `[SRC-TARGET]` `native-profile.mjs:221-281`（`shadowingInstalls` + `removeProfileInstalls`）。 | 解决 DSH 优先加载 profile 旧包遮蔽发行新包的问题，又不破坏开发者本地调试；代价是要解析 `pnpm-lock.yaml`。 | 按包管理器 lockfile 格式区分 registry 版本与非 registry 覆盖来源。 | lockfile 写入失败时会保底继续启动，需在下次启动重对齐。 | 无条件删用户插件 → 毁掉本地开发覆盖；完全不管 → 发行版升级后旧副本永久遮蔽新修复。 |
| 桌面端机构 OIDC 登录与在飞请求切换 | 仅在登录期启临时 `127.0.0.1` 独占回调服，按 `min(30m, expiresIn/2)` 续期，并用 `accountEpoch` 在流式读取时校验并在切换账号时立即 abort。 | `[SRC-TARGET]` `packages/dsh-oidc/src/host/{desktop-oidc,oidc,gateway-backend,token-lifetime}.js`。 | 缩小本地监听窗口，防短命 token 刷新风暴与跨账号流式串台；代价是封装 stream lease 与取消信号。 | 替换网关发现路径与凭据库存储键，加 CI 审计禁真 `clientId` 进仓库配置。 | 依赖机构网关遵循 LiteLLM OAuth 或 `oidc-llm` 协议；未实测真实校园网关。 | 固定 30 分钟续期窗口遇 15 分钟短 token 会每次请求狂刷；不 abort 在飞流会导致换号后上下文串租户。 |
| 机构需要频繁更新配置/技能但不想重发安装包 | 把配置/Skills 更新与软件二进制更新拆开，强制 HTTPS + Ed25519 验签 + SHA-256 + 客户端/DSH 版本与能力门禁。 | `[SRC-TARGET]` `content-update-protocol.mjs:4-120`（`CONTENT_LIMIT = 16 MiB`、disjoint URL、`incompatible()`）。 | 机构可独立按学期推送校历与技能包，同时阻断不兼容或被篡改内容；代价是需维护私钥签发流水线。 | 若单源与分源并存，强制校验配置源与技能源路径互斥、禁止 query/hash/凭据。 | 依赖客户端内置正确发行者公钥，不能替代二进制层漏洞修复。 | 未签名直接拉远程 JSON/技能 → 中间人或桶权限失误直接向全校终端注入恶意提示与工具。 |
| 多个机构基于同一公版做定制易滑向维护地狱 | 用 `core.lock.json` 锁公版提交 + `coreBase` 声明式继承追加机构插件/技能，明确禁止机构版复制第二套 UI、壳与更新器。 | `[DOC]` `docs/EDITIONS.md:1-35`；`[SRC-TARGET]` `prepare-native.mjs:107-111` SHA-256 锚定构建。 | 通用修复自动惠及全部机构版，边界可由“脱离机构仓独立构建公版”做 CI 校验；代价是公版必须预留足够扩展点。 | 定义机构版允许追加的目录边界与独立构建门禁，并用数据目录归属标记（`.eduwork-desktop-home.json`）防跨版混用目录。 | 机构一旦要求大改核心 UI 交互，声明式追加层会承压。 | 每家学校 fork 一套完整仓库 → 上游 DSH 每次发 RC 都要 N 倍返工。 |

## 6. 失效条件与降级

| 触发 | 行为 |
|---|---|
| 用户把旧版或其他发行版目录指给本应用 | `.eduwork-desktop-home.json` 归属/schema 校验不匹配或损坏 → **硬拒绝启动**并保留原目录 |
| 上游 DSH 改动被锚定的 12 个源文件之一 | `prepare-native.mjs` SHA-256 或单点替换检查失败 → **构建期硬中止** |
| 发行版配置 `eduwork.jsonc` 指向未安装插件或无效 OIDC | 启动前预校验抛中文定位错误，不进入半残运行态 |
| 内容更新包签名不符 / 版本或能力不兼容 | `verifiedManifest` / `incompatible` 拒绝应用，保持内置或上一有效修订 |
| 账号登出或切换机构时仍有模型流在飞 | `createGatewayScope` 检测到 `accountEpoch` 变化，立即 abort 在飞响应流 |
| 系统无托盘支持 | `desktop.closeAction: "tray"` 自动退化为关闭窗口即退出 |

## 7. 开放问题

- [ ] `[OPEN]` 发行版目前锁 `DSH 0.2.2-rc.3`（`qualifiedDesktopBaseline` 尚无 `0.3.0-rc.4` 条目），迁往 `0.3.0` 线时 12 个上游锚点与 `distribution-policy` 16 个 entry ID 是否需增补？
- [ ] `[OPEN]` `packages/dsh-remote-access` 自托管中继的端到端加密与 `packages/dsh-auto-approval` 的规则引擎细节尚未逐行审计。
- [ ] `[OPEN]` 仓库 `packages/` 15 个包中，日历/桌宠/外部智能体未入 `awesome-dsh-plugin` 注册表，独立复用的兼容边界待验证。
