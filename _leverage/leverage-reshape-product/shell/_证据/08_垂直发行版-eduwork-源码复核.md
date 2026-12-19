---
title: "源码复核：ECNU/EduWork（垂直教育发行版）"
domain: reshape-product
kind: evidence
positioning: "一手复核 ECNU/EduWork@2b66dc7：16 项隐私禁行覆盖层、生成式默认 bundle + 3-way rebase、OIDC 网关与 Ed25519 签名内容更新。"
read_when: "核对 shell/16_垂直发行版-eduwork.md 的隐私加固、机构 OIDC 网关、profile 装配与版本钉死机制。"
status: observed
updated: 2026-12-19
---
# ECNU/EduWork 源码复核

> **固定快照**：直接只读复核本地克隆仓库 `.work/repos/ECNU__EduWork` 的固定提交 [`2b66dc7cd63e28cd73797d481000cef38ac4f4d2`](https://github.com/ECNU/EduWork/commit/2b66dc7cd63e28cd73797d481000cef38ac4f4d2)（2026-12-18 17:20:37 +0800，`fix(about): support edition release notes for the running version (#505)`），对比注册表 Sync 0009（`edb224dca`）12 个 `ECNU/EduWork#dsh-*` 子包条目与本机 `@deepseek-ai/dsh@0.3.0-rc.4`。**未执行构建、安装或测试**（`[RUN]` 仅限只读 git/文件检查）。
>
> **标记**：`[DOC]` 仓库文档/配置注释；`[SRC-TARGET]` `2b66dc7` 一手源码；`[TEST]` 仓库 135 个测试文件声明（存在≠本轮执行）；`[CI]` `.github/workflows/` 12 个工作流声明。

## 0. 坐标与结构事实

| 项 | 值 | 来源 |
|---|---|---|
| 仓库 / 许可证 | `ECNU/EduWork`；原创贡献 `MulanPSL-2.0`（历史 MIT 边界见 `LICENSING.md`） | `[DOC]` `README.md:11,139` |
| 固定提交 | `2b66dc7cd63e28cd73797d481000cef38ac4f4d2`（2026-12-18 +0800） | `[RUN]` `git log -1` |
| 影响力（2026-12-19 实时） | **502★**（pushed `2026-12-18`；2026-12-05 为 476★ / 60 forks），主仓级星标 | `_digested/_data/health.md` / `live-2026-12-19.json` |
| 注册表收录子包 | **12 条跨 9 类**：`tools`×3（`dsh-decision`/`dsh-literature`/`dsh-mail`）、`session`×2（`dsh-message-edit`/`dsh-side-chat`）、`ui`（`dsh-annotation`）、`security`（`dsh-auto-approval`）、`docs`（`dsh-knowledge-studio`）、`memory`（`dsh-memory`）、`identity`（`dsh-oidc`）、`remote`（`dsh-remote-access`）、`workflow`（`dsh-verymath`） | `[CAT]` `data/plugins/ECNU__EduWork--*.yml` |
| 仓库内实际包数 | `packages/` **15** 个目录（较注册表多 `dsh-academic-calendar`、`dsh-desktop-pet`、`dsh-external-agents`）+ `dsh-plugins/` **28** 个发行内建插件（含 `calendar`、branding、skill-control、workbench、user-guide） | `[SRC-TARGET]` 目录实测 |
| 宿主钉版 | `config/desktop-build.json` 指向 `third_party/dsh/candidate-v0.2.2-rc.3/LOCK.json`：锁定 `@deepseek-ai/dsh@0.2.2-rc.3`（commit `38a6a5c9`、`pnpm@11.28.5`、`node@24.22.1`、带 SHA-256 与 `dshIntegrity` SHA-512） | `[SRC-TARGET]` `LOCK.json:1-40`、`dsh-compatibility.mjs:33-48` |
| 测试与 CI 声明 | 根目录 `tests/` + `dsh-host/test/` + `dsh-electron/tests/` 共 **135** 个测试文件；`.github/workflows/` **12** 个工作流 | `[TEST][CI]` 目录统计（未执行） |

## 1. 隐私加固：不是环境变量口号，而是位于用户配置之上的强制 patch 覆写

- **`dsh-host/distribution-policy.mjs:1-17`** 冻结 **16 个条目 ID**（`disabledDistributionEntries`）：
  - 遥测与日志上报：`session-telemetry-otel`、`session-log-deepseek`、`plugin-package-inventory-deepseek`、`desktop-product-telemetry`、`product-analytics`；
  - 官方反馈与会话日志 UI：`ui-message-feedback`、`message-feedback`、`command-feedback`、`ui-settings-session-log`；
  - 官方账号体系：`deepseek-account`、`account-controller`、`ui-settings-account`、`ui-account-notifications`；
  - 发行替换冲突项：`eduwork-native-reveal`、`skill-office`、`workspace-dependencies`。
- **执行层级（`dsh-host/prepare-native.mjs:63,129`）**：构建期输出 `desktop-host/lib/distribution-policy.patch.json`，并将上游 `apps/desktop-host/src/index.ts` 的 `patchFiles: []` 精确替换为 `patchFiles: [join(import.meta.dirname, 'distribution-policy.patch.json')]`。在 DSH `runProfile` 叠加顺序中，`patchFiles` 位于 profile/home 用户配置**之后**，每次启动与官方 profile 重载均重新强制应用。
- **测试断言（`dsh-host/test/native-020.test.mjs:55-67`）**：构造用户层将全部 16 项显式设为 `disabled: false`，经真实 `applyEntryPatches` 叠加 `distributionPolicy()` 连续 3 轮重载，断言 16 项全部保持 `disabled: true`（测试未在本轮执行）。
- **配套隔离**：启动环境同时注入 `DSH_TELEMETRY_DISABLED: '1'`（`dsh-host/product-profile.mjs:193`）；Host stdout/stderr 经 `dsh-host/redacted-log.mjs:3-23` 整行脱敏 `[?&]token=`，且单行超 16,384 字符直接整行丢弃（防止未脱敏尾部泄露）；子进程环境主动删除 `ELECTRON_RUN_AS_NODE` 防止泄露给外部 Electron 编辑器（`prepare-native.mjs:30-31`）；发布审计测试拒绝真实 OIDC `clientId` 混入配置（`tests/eduwork-deployment-privacy.test.mjs:8-21`）。
- **诚实边界**：`distribution-policy.mjs:2` 与 `README.md:131` 明确说明该策略不修改模型 API 请求头，正常调用远程模型/搜索/邮件/媒体服务仍发送任务所需数据。

## 2. 宿主隔离、Profile 装配与 3-Way 默认值 Rebase

- **数据目录与归属锁（`dsh-electron/src/desktop-paths.mjs:5-61`、`dsh-host/product-profile.mjs:54,86-97`）**：
  - 程序目录与用户数据目录强制互斥（`assertSeparateRoots` + `inside(product, home) || inside(home, product)` 拒绝）；
  - `home` 落于 `join(dataRoot, 'dsh')`，首次启动以原子写（`wx` + `fsync` + `rename`）落盘 `.eduwork-desktop-home.json`（`schemaVersion: 1, shell, distribution`）；若标记损坏或属于其他 shell/edition 直接拒启动。
  - 原生 profile 名为 **`profiles/desktop-017`**（与旧 `0.1.5` 的 `profiles/desktop` 并存留作回退，`product-profile.mjs:95`、`native-profile.mjs:285`）。
- **“生成式默认 bundle + 3-Way Rebase”装配（`dsh-host/native-profile.mjs:131-164,283-310`）**：
  - 将发行版部署默认值写成普通 bundle `@eduwork/generated-profile/cordis.patch.yml`（置于 `profile/node_modules/@eduwork/generated-profile`），位于用户 `profile/cordis.patch.yml` **之下**（Settings/configEditor 仍独享用户文件）；
  - 发行版升级时对 `previous / next / saved` 做递归三方 `rebaseNativeConfig`（拒绝 `__proto__/constructor/prototype` 原型污染），并用 `.eduwork-profile-update.json` journal 保证中断可续完，避免用户改过的项被覆盖、未改过的项滞留在旧默认；
  - **`shadowingInstalls`（`native-profile.mjs:221-281`）**：自动识别用户先前从 npm registry 安装、现已被发行版自带的同版或更旧副本，从 `profile/node_modules` 与 `pnpm-lock.yaml` 摘除以免遮蔽发行版新包；若用户装了更新版或 git/path/tarball 源则保留尊重用户选择。
- **上游源码 SHA-256 精确锚定（`dsh-host/prepare-native.mjs:14-17,105-111`、`dsh-host/upstream-inputs-pinned-source.json`）**：对 12 个上游 DSH 文件（`host-process.ts`、`desktop-host/src/index.ts` 等）逐一校验 SHA-256，并用 `text.split(before).length !== 2` 单点匹配替换，上游改动任一锚点即在构建期 fail-loud；同时 `config/distributions/generic.json:259-273` 显式停用 4 个官方 UI 行（`ui-brand-official`/`ui-conversation`/`ui-agent-preset`/`ui-skill`）替换为 EduWork 品牌实现。

## 3. 机构 OIDC 网关与 Ed25519 签名内容更新

- **机构 OIDC 模型网关（`packages/dsh-oidc/src/host/`）**：
  - 支持 LiteLLM OAuth（`/.well-known/litellm-cli-auth`）、实验性 `oidc-llm`（`/.well-known/openid-configuration`）及纯 OIDC 身份登录（`config/desktop/eduwork.jsonc:211-249`），多机构各自独立存储会话（`DSH_OIDC_<ID>_SESSION`）；
  - `DesktopOidcBackend`（`desktop-oidc.js:18-79`）仅在登录时启临时 `127.0.0.1` 独占回调服（`requestTimeout`/`headersTimeout` 10s、`maxHeadersCount` 32、最多 32 个并发流、默认 10 分钟 TTL），发现文档端点强制 HTTPS（仅 `allowInsecureDevelopment: true` 放行 HTTP，`oidc.js:49-59`）；
  - `token-lifetime.js:5-15` 按 `refreshAt = expiresAt - min(30m, expiresIn / 2)` 适配短生命周期令牌；`gateway-backend.js:21-90` 的 `createGatewayScope` 校验 `accountEpoch` 与 `gatewayRevisions`，账号切换/登出时立即 abort 全部在飞流式响应并拒绝跨 provider 凭据读取。
- **签名配置与 Skills 内容更新（`dsh-host/content-update-protocol.mjs:4-120`）**：
  - 将“软件二进制更新（GitHub Releases / Sparkle）”与“机构配置/Skills 内容更新（`contentUpdates`）”解耦；
  - 强制无凭据/无 query/无 hash 的 HTTPS 源，分源时 `baseURL` 与 `skillsBaseURL` 必须路径互斥；强制 **Ed25519** 公钥验签（`verify(null, payload, publicKey, signature)`），检查 `publisher`/`channel`/`revision`/`requires`（`minClient`/`maxClientExclusive`/`dsh`/`capabilities`/`platforms`）与 16 MiB 上限 + SHA-256 摘要 + 同源子路径约束。
- **公版 vs 机构版分层（`docs/EDITIONS.md:1-35`）**：机构版（如 `EduWork-ECNU`）通过 `core.lock.json` 锁公版提交，经 `edition/distribution.json` 的 `coreBase` 追加校内插件与技能，不复制第二套桌面壳、UI 或更新器。

## 4. 核验缺口（OPEN）

1. 本轮未运行 135 个测试或 `pwsh` 装配脚本，上述机制均为源码与测试定义级证据（无 `[RUN]`）。
2. `packages/dsh-remote-access` 中继协议加密细节与 `packages/dsh-auto-approval` 规则引擎未逐行通读。
3. 发行版当前锁 `DSH 0.2.2-rc.3`（`qualifiedDesktopBaseline` 白名单尚未收录 `0.3.0-rc.4`），升至 `0.3.0` 线的 12 个上游 SHA-256 锚点迁移成本尚未实测。
