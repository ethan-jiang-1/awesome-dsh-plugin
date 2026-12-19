---
title: "证据 01 · DSH 源码定位（0.3.0-rc.4）"
domain: lifecycle
kind: evidence
positioning: "本册全部 [DSH] 断言的原始定位：包 + 文件 + 行号 + 它到底保证了什么（0.3.0-rc.4 实读复核）。"
read_when: "要复核某条 [DSH]；或基线升级时批量重扫引用。"
status: observed
updated: 2026-12-19
budget: 145
---
# DSH 源码定位

> **基线**：`@deepseek-ai/dsh@0.3.0-rc.4`（含 **388** 个 `@deepseek-ai/*` 依赖包），读取位置为全局安装目录 `…/lib/node_modules/@deepseek-ai/dsh/`（本机 `Node v24.23.0` · `pnpm 11.28.5`）。2026-12-19 由 `0.2.1-rc.3` 升级逐行重扫；行号为该发行物内实读行号，后续升级可能平移。

## 1. CLI 与 profile 归属

| 断言 | 定位 | 保证了什么 |
|---|---|---|
| `desktop` 不可由 CLI 启动或管理 | `dsh` · `lib/bin-W6I3O0EG.js:35`（`rejectElectronProfile`）、`:111`（启动）、`:118`（`plugin`） | 两处均拒 `desktop`（不区分大小写）；除非 carrier 传入 `manageDesktopProfile` |
| carrier 才能管 | `dsh` · `lib/bin-W6I3O0EG.js:97-100`、`:122`、`:211-214` | `manageDesktopProfile` 是 `runCli()` 的**程序化选项**，不是命令行参数 |
| profile 只能单选 | `dsh` · `lib/bin-W6I3O0EG.js:30-33` | `selectProfile` 拒绝重复 `--profile` |
| 自定义 profile 不由启动创建 | `dsh-app-boot` · `lib/index.js:3098` | 抛 `profile "X" does not exist; create it with 'dsh plugin --profile X add <package>'` |
| 出厂模板迁入独立包（7 个，无 `desktop`） | `dsh-official-bundles` · `lib/index.js:4-16` | `PROFILE_TEMPLATES` 含 `acp` / `web` / `headless` / `sdk` / `sdk-preset` / `sdk-minimal` / `cua-mcp`（较 0.2.1-rc.3 新增 `sdk-preset`、`cua-mcp`），仍**无 `desktop`**；另声明 `RETIRED_BUNDLES`（`:27-32`） |
| 无模板时的默认层 | `dsh-official-bundles` · `lib/index.js:34` | `DEFAULT_PROFILE_BUNDLES = ["@deepseek-ai/dsh-base"]` |
| 出厂可选 / 按需 / 连接器 bundle | `dsh-official-bundles` · `lib/index.js:43-63`、`:65`、`:71-79` | `OPTIONAL_BUNDLES` 19 个（默认关）、`ON_DEMAND_BUNDLES` 2 个、`CONNECTOR_BUNDLES` 7 个 |

## 2. 安装与并发写锁

| 断言 | 定位 | 保证了什么 |
|---|---|---|
| CLI 安装转发 pnpm + 桌面写锁 | `dsh` · `lib/plugin-Faq1Np55.js:5,12,39-42,65,91-94` | 从 `@deepseek-ai/dsh-official-bundles` 导入模板；非 `desktop` 自动 `initProfile`；`desktop` 调 `requireDesktopProfile`（校验 `package.json` 存在）并用 `withFileLock(package.json)` 串行跑 `runProfilePnpm` |
| 不兼容时给豁免命令 | `dsh` · `lib/plugin-Faq1Np55.js:96`；`dsh-app-boot` · `lib/index.js:1426-1482` | 优先读 `engines.dsh`，缺省回落 `@deepseek-ai/dsh*` peer（仍不读 `dsh.compatibility.*`）；不兼容打印 `allow-version … --accept-risk` 精确豁免命令 |
| git 包需 allowBuilds | `dsh` · `lib/plugin-Faq1Np55.js:98` | 检测 `git+`/`github:`/`.git` 参数失败时，提示把精确包名加入 profile 的 `pnpm-workspace.yaml` 的 `allowBuilds` |
| 跨进程写锁与原子写边界 | `dsh-atomic-write` · `lib/index.js:63,207`；`README.md:83-85,124-127` | `writeFileAtomic` 用 `wx` 写同目录替身再 rename；`withFileLock` 建 `<file>.lock`（`wx`）；读者无锁，但**不做 `fsync`** 且仅限单机单 PID 命名空间 |
| 安装后 reconcile（含平台与 patch 预检） | `dsh-plugin-manager` · `lib/types/operations.js:97-137`、`:655` | 新装且声明 `dsh.bundle` 才 `push` 进 `dsh.profile.bundles`（`:128`）；校验 `platforms`（`:117`）并预解析 patch（`:126`）；**不重新启用旧依赖** |
| 非 bundle 只警告 | `dsh-plugin-manager` · `lib/types/operations.js:113` | 输出 `declares no dsh.bundle — installed as a plain dependency, not a profile layer` |
| 私有运行锁目录 `.plugin-manager` | `dsh-plugin-manager` · `lib/types/operations.js:222-235,324-328` | 以 `0o700` 建 `.plugin-manager/logs`，以 `0o600` 写 `run.json` 与 `pnpm.log`，防止孤儿 pnpm 进程与继任操作踩踏 profile |
| 安装语义是"当前 profile" | `dsh-plugin-manager` · `package.json` description；`lib/types/index.js:1064,1508` | 自述 *Current-profile plugin and bundle management shared by dsh CLI, Web and agent tools*；`installBundle(spec, options)` 无 profile 参数；`change()` 走 `withFileLock` |
| 移除需要停宿主（无 HMR 时） | `dsh-plugin-manager` · `lib/types/tools.js:16` | 文案：*This profile runs without HMR; tell the user to stop DSH and run `dsh plugin --profile <profile> remove <bundle>`* |

## 3. 启动、路由准入与子进程环境

| 断言 | 定位 | 保证了什么 |
|---|---|---|
| 补丁叠加顺序 | `dsh` · `lib/profile-boot-CNviJeja.js:224-230` | bundle（按 roster 顺序）→ profile → home（`$DSH_HOME/cordis.patch.yml`）→ `--patch` → telemetry |
| 根 `cordis.yml` 每次重写 | `dsh` · `lib/profile-boot-CNviJeja.js:217-223` | 防 Loader 回写导致下次启动重复插入 |
| home 层路径 | `dsh` · `lib/profile-boot-CNviJeja.js:111-118` | `homePatchPath()` 按每次调用解析 `$DSH_HOME/cordis.patch.yml`，压过 profile 层 |
| 救援：用出厂模板重建 | `dsh` · `lib/profile-boot-CNviJeja.js:147-200` | 读 `PROFILE_TEMPLATES`（`:149`）；staging 目录 + rename 可回滚；拒绝出厂同名 profile（`:154-155`） |
| 整体失败、清理与 ready 提交 | `dsh` · `lib/profile-boot-CNviJeja.js:267-340` | 失败先 dispose 再抛；5s 强退；仅 `!aborted && fiber.state === 2 && loader` 提交 ready（`:327`） |
| 失败分级与 required 名单（10 项） | `dsh-app-boot` · `lib/index.js:5584-5595,5773,5785,5829` | 非 required 行失败给 `warning: N entry did not activate`（`:5773`）；`requiredStartupEntryIds` 扩至 10 项（新增 `tool-registry-native`、`tool-registry-ptc`），命中升级为 `startup failed`（`:5785,5829`） |
| `disabled` 支持 `!!js` 且异常算禁用 | `dsh-app-boot` · `lib/index.js:4352,5154` | schema 允许 `true` 或 `loaderExpression`；`enabledEntry()` 在启动期求值 |
| 重启原因 | `dsh-plugin-manager` · `lib/types/index.js:1486-1515` | 有 `hmr` 时调 `hmr.reconcileProfile` 给 `restartReason`；无 `hmr` 给 `application: 'restart-required', restartReason: 'no-hmr'` |
| HTTP 路由原生准入（0.2.3+ / 0.3.0） | `dsh-host-webserver` · `lib/index.js:378,653-675`；`README.md:63,75,93,140` | `authPolicy()` 默认 `auth ?? "required"`；`authorize()` 经 `webserver/authorize` 验权，无鉴权监听时非 `anonymous` 返回 503（注：`<=0.2.2` 忽略 `WebRoute.auth`） |
| 子进程剥离敏感环境变量 | `dsh-subprocess` · `lib/index.js:102,120` | `SENSITIVE_ENV_PATTERN = /KEY\|PASSWORD\|SECRET\|TOKEN/i` + `scrubbedParentEnv()` 剥离敏感变量及全部 `DSH_*` |

## 4. 两个面

| 断言 | 定位 | 保证了什么 |
|---|---|---|
| 官方 Desktop carrier 契约 | `dsh` · `README.md:16,57,59` | `desktop` 保留给 Electron；bundled command 传 `manageDesktopProfile`；`@deepseek-ai/dsh/profile-boot` 共享生命周期并保留 home patch |
| 同一份 web 层 | `dsh-web-app` · `cordis.patch.yml:402-405` | 注释写明侧栏 Plugins 页经 `pluginManager` Remote 管当前 profile；`ui-plugin-manager` 在本层 |
| Desktop 靠 profile 名分叉 | `dsh-web-app` · `cordis.patch.yml:43,55,357,375` | `ctx.get('profileContext')?.name !== 'desktop'` |
| 平台相关行与宿主服务 | `dsh-base` · `cordis.patch.yml:16-21,123` | `plugin-manager` 在有 profile 上下文时启用；`tool-plugin-manager` 默认关；`desktopPlatform` 仅在 `name === 'desktop'` 取平台 |
| 客户端组合版本 hash | `dsh-client-modules` · `lib/index.js:698,742` | `comboRevision(resources)` 对有序行集合做 hash |

## 5. 首启

| 断言 | 定位 | 保证了什么 |
|---|---|---|
| 账本升序、一次一个 | `dsh-client-ui-settings-general` · `lib/client.js:2,10` | `onboardingSteps` 按 `order` 排序；每次只渲染 `onboardingStep.id` 一个（0.3.0-rc.4 客户端产物已压缩成短行） |
| 自带 `welcome-notice` 与 `deepseek-official` | `dsh-client-ui-settings-models` · `lib/client.js:20` | `const nativeShell = 'dshDesktop' in globalThis`；仅 `!nativeShell` 时注册 `welcome-notice`（`order: -100`）；始终注册 `deepseek-official` |

## 6. 复核方式

```sh
cd "$(npm root -g)/@deepseek-ai/dsh"
sed -n '30,36p' lib/bin-W6I3O0EG.js
sed -n '39,45p;90,99p' lib/plugin-Faq1Np55.js
sed -n '5584,5595p' node_modules/@deepseek-ai/dsh-app-boot/lib/index.js
sed -n '97,137p' node_modules/@deepseek-ai/dsh-plugin-manager/lib/types/operations.js
sed -n '653,675p' node_modules/@deepseek-ai/dsh-host-webserver/lib/index.js
```

升级基线时按上表逐行重读；行号平移就改行号，**不要改结论方向**。
