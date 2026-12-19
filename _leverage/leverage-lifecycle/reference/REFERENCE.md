---
title: "REFERENCE · 被 DSH 认可的那一条分发路径"
domain: lifecycle
kind: playbook
positioning: "一条能同时写进 web 与 Desktop 文档的装法：发 bundle、在应用内装，CLI 只作 web 自动化；附偏离登记表。"
takeaway: "应用内安装是当前 profile 相对的，所以两面同一句话；--profile 是面绑定的，所以必然要写两条、必然错一条。"
read_when: "要定一个产品的分发方式；或解释为什么只写 --profile web 会让 Desktop 用户装不上。"
status: living
updated: 2026-12-19
budget: 215
---
# 被认可的那一条路

> 这一篇只给一条路和它的边界，四阶段的细节在 [`INSTALL`](../install/README.md) / [`BOOT`](../boot/README.md) / [`CONFIG`](../config/README.md) / [`FIRST-RUN`](../first-run/README.md)。

## 0. 三个动作

1. **发一个 bundle**：包里声明 `dsh.bundle.patch`，patch 里放你的 loader 行。
2. **让用户在他正在跑的那个界面里装**：`dsh web` 和 Desktop 用的是**同一个**侧栏 Plugins 页。
3. **文档只写这一段安装说明**；CLI 命令作为"web 面自动化"附在后面，并标明它不覆盖 Desktop。

这条路的全部优越性来自一个事实：**动作 2 没有 profile 参数**。

## 1. 分发物长什么样

最小可用形态（照抄可跑，实测见 [`_证据/02`](../_证据/02_隔离实测记录.md) E4）：

```json
{
  "name": "your-product",
  "version": "0.1.0",
  "type": "module",
  "main": "lib/index.js",
  "exports": { ".": "./lib/index.js", "./client": "./lib/client.js" },
  "dsh": {
    "bundle": { "patch": "./cordis.patch.yml" },
    "client": { "platform": "web", "inject": ["@deepseek-ai/dsh-client-ui-slots"] }
  }
}
```

```yaml
# cordis.patch.yml
- insert:
    - id: your-product        # 稳定 id,发布后不改
      name: 'your-product'    # 解析到本包
```

**`dsh.client` 只有你带浏览器部分时才写**；`inject` 写你实际用到的客户端包，不要多写。

可选但建议的版本声明：`engines.dsh`——宿主真读的门，缺省时回落到 `@deepseek-ai/dsh*` peer 范围 `[DSH]`（`dsh-app-boot/lib/index.js:1426-1482`）。`dsh.compatibility.*`（如 `dshReleases` / `minimum` / `tested`）是给市场、CI 与安装证据看的元数据，`0.3.0-rc.4` 的宿主仍**不读**它，**不能当第二道门**。

**若插件通过 `ctx.webServer.register(...)` 暴露本地 HTTP 路由（DSH `0.2.3+` / `0.3.0` 路由准入）**：`0.3.0-rc.4` 的 `dsh-host-webserver` 默认 `auth ?? "required"` `[DSH]`（`dsh-host-webserver/lib/index.js:653-675`），但 **`<=0.2.2` 直接忽略 `WebRoute.auth`**。因此二选一：① 仅面向新版时，声明 `auth: "required"` **并把 `engines.dsh` 收窄到 `>=0.2.3`**（缺版本门仍会暴露给旧版宿主）；② 需兼容 `<=0.2.2` 时，在路由入口 fail-closed 调用 `connection.requestRejection(req)` / `connection.admit(req)`，或只给自有前端用时改走 `ctx.connection.fetch.register(...)`（`site/guides-content.mjs:866-908`）。

## 2. 用户怎么装

| 面 | 应用内（推荐，唯一两句通用） | CLI（只覆盖**当前 home** 的 web） |
|---|---|---|
| `dsh web` | 侧栏 **Plugins** 页 → 搜索/填入 → 安装 | `dsh plugin --profile web add <pkg>` |
| Desktop（保留名 carrier） | **同一个** Plugins 页 | **不可用**：`--profile desktop` 被 CLI 拒绝 |
| Desktop（社区壳，如 dsh-desktop） | **同一个** Plugins 页（作用在它自己的 `web` profile） | **不命中**：`--profile web` 写当前 home 的 `profiles/web`（默认 `~/.dsh`），壳用 `userData/harness/profiles/web`（`index.ts:1567`）`[SRC-TARGET]` |

> 社区壳证据钉在 `dataelement/dsh-desktop@1a6212e`；profile/home 细节见 [`SURFACES`](./SURFACES.md) §1。

- 两面的 Plugins 页来自同一个客户端包 `@deepseek-ai/dsh-client-ui-plugin-manager`，它挂在 `dsh-web-app` 层，而 web 与 Desktop 共用这一层 `[DSH]`（`dsh-web-app/cordis.patch.yml:402-405`）。
- 它背后是同一个宿主服务 `plugin-manager`，在 `dsh-base` 层、**有 profile 上下文就启用** `[DSH]`（`dsh-base/cordis.patch.yml:16-21`）。
- 这套服务自述为 *Current-profile plugin and bundle management shared by dsh CLI, Web and agent tools* `[DSH]`；`installBundle(spec, options)` 无 profile 参数 `[DSH]`（`dsh-plugin-manager/lib/types/index.js:1064`），且所有写操作经 `dsh-atomic-write` 的 `withFileLock` 串行化（`:1508`）。**但“当前 profile/home”是壳决定的**：应用内装对两种 Desktop 都成立，CLI 对两种都不成立（见 [`SURFACES`](./SURFACES.md) §1）。
- 若需用 CLI 装预构建 Release tarball，因为 profile 本身是 pnpm workspace 根，命令必须带 `-w`：`dsh plugin --profile web add -w "<tarball>"`；刚发 npm 未满 24h 要立即验证时，必须钉版本号 `add <pkg>@1.2.3`（详见 [`INSTALL`](../install/README.md) §1.1）。

**给产品的 README 只需要一句**：

> 在 DSH 的 **Plugins** 页安装 `your-product`（`dsh web` 与 Desktop 通用）；或用命令行：`dsh plugin --profile web add your-product`（**仅 `dsh web`**；社区桌面壳的 `DSH_HOME` 是私有的，`--profile web` 不命中）。

## 3. 三个必须

1. **必须声明 `dsh.bundle.patch`。** 不声明也能装、也返回 0，但只算普通依赖、**不进 `dsh.profile.bundles`**，于是永不加载——只给一句 stderr `declares no dsh.bundle` `[RUN]`。
2. **必须用稳定的 row id + 自己的命名空间。** id 发布后不改；与"单装同款"并存时，同 id 会重复注册或互相覆盖 `[CARD]`。
3. **必须自己回答首启。** 原生只给一道令牌门，没有向导 `[RUN]`；不回答就等于把"第一次看到什么"交给用户猜。做法与代价见 [`FIRST-RUN`](../first-run/README.md)。

## 4. 偏离登记表（单源）

> 这里登记所有“不在原生路径上”的做法。**卡片只链接本表，不重复论证。** 没有登记 = 不允许；每个偏离都要写代价与退出条件。

| 模式 | 何时允许 | 代价 | 退出条件 | 代表卡 |
|---|---|---|---|---|
| 自带安装器 / launcher | 产品根本不是插件（shell） | 安装/启动/更新/降级全归自己；两面各维护一套 | 产品回到 bundle + 应用内装 | shell 卡 |
| 只发 CLI 一条命令 | 明确只面向 `dsh web` | 保留名 carrier 装进当前 home 的 `profiles/web`；社区壳装进当前 home 的 `profiles/web` 而它用 `userData/harness`。两种都看不到；必须写“仅 web + home 不同” | 提供应用内装 | [`INSTALL`](../install/README.md) §2 |
| 配置放自己的文件 | 与宿主无关 / 需跨 profile | 用户记第二个位置；不跟随 profile 备份 | settings 能表达 | [`CONFIG`](../config/README.md) §1 |
| 自带更新器 | **不推荐**；仅应用/shell | 与宿主升级竞态；自己定义降级 | 宿主升级路径覆盖 | [`boot/22`](../boot/22_重启取证-dsh-update-checker.md)（有条件） |
| `.tgz` / Release tarball / 本地路径 | 内网/离线/审计；或含 `node-pty` 等原生构建脚本避免污染 profile（Sync 0009 已有 2,840/16,390 = 17.3% 用 `tarball`） | 来源签名自负；CLI 安装必加 `-w`；禁 `/releases/latest/download/<带版本号>.tgz`（发新版即 404）；`file:` 相对路径按 profile 目录解析 | 有预构建无 native-build npm 包 | [`INSTALL`](../install/README.md) §1.1、§2 |
| 自管 OAuth MCP 客户端（绕过 `dsh-mcp-client`） | 远端 MCP 要求会过期刷新的 OAuth 2.1 令牌（静态 config 无法动态注入头） | 令牌文件 `0600` 明文落盘不随 `DSH_HOME`；需自维护连接、命名对齐与 15s mtime 热重同步 | 官方 `dsh-mcp-client` 支持 `authProvider` | [`CONFIG`](../config/README.md) §1.1（`AiToEarn`） |
| 运行时 reclaim 宿主行 | 必须与宿主设置开关共存 | 所有权竞态；宿主改语义就失效 | 宿主提供正式设置项 | [`config/32`](../config/32_三档接管-dsh-free-search.md)（有条件） |
| 外部工具直接改 profile | 宿主起不来 / 救援 | 绕过 `pluginManager` 与版本门；必须显式告知 | 宿主救援（`--from-default-profile`）可用 | [`boot/24`](../boot/24_事务式修复-dsh-doctor.md)（有条件） |
| npm scripts 做自检/生效 | 只在仓库/包目录内自证；安装/卸载不要用脚本 | 用户找不到入口；不是原子安装；脚本漏发就 404 | 有 `dsh plugin` / settings 入口 | [`install/11`](../install/11_装后自证-cfbridge.md)、[`boot/25`](../boot/25_装完还要一步-dsh-context-guardian.md)（有条件） |

**启动体验用 bundle 内的插件实现**（首屏注入、预置会话、工作区）**不构成偏离**：仍是应用内装、同一份 bundle，只是多一块 UI 或一次首启动作。载体见 [`FIRST-RUN`](../first-run/README.md) §6。

### 4.1 不接受的做法（不要抄）

1. **插件自更新/自重启宿主**：原生给 `restart-required`；自己重启 = 接管宿主生命周期。
2. **运行时抢别人行的所有权**：默认用安装期 patch；reclaim 只作共存补丁。
3. **写死用户 home / `D:\`**：路径必须从 `DSH_HOME`/settings 派生。
4. **用“无 peer”绕版本门**：应声明 `engines.dsh`/peer，让宿主在安装期拦。
5. **把第三方市场当语义标准**：host 的 `pluginManager`/loader 才是事实源；市场只是消费者。
6. **给插件发明自带安装器/`.bat`**：原生是 bundle + 应用内装；只有 shell 才谈安装器（见 [`install/13`](../install/13_三条安装路径与空安装器-dsh-free-models-hub.md)）。

**偏离不是错，不登记才是错。**

## 5. 七条禁止

1. **禁止把 `dsh plugin --profile desktop add ...` 当安装说明。** 普通 CLI 直接被拒（见 [`SURFACES`](./SURFACES.md) §2）。
2. **禁止在文档里只写 `--profile web` 且不提 Desktop。** 这正是本册存在的理由；社区桌面壳还要写清 `DSH_HOME` 不同，否则“只写 web”也会对两者说谎。
3. **禁止用 `$DSH_HOME/cordis.patch.yml` 给所有 profile 供货。** 它能覆盖行，不能提供包；插入未安装的包会 `ERR_MODULE_NOT_FOUND` + `warning: 1 entry did not activate`，表现为"功能静默缺失"。只有宿主自己的启动关键行会升级为启动失败——`0.3.0-rc.4` 的 `requiredStartupEntryIds` 固定 **10** 个（`agent-loop` / `tool-registry-native` / `tool-registry-ptc` / `webserver` / `web-runtime` / `modules` / `connection` / `headless-runner` / `acp` / `sdk-jsonrpc-server`），**第三方插入的行不在这个名单里，永远是告警** `[RUN]` `[DSH]`（`dsh-app-boot/lib/index.js:5584-5595`、`:5773`、`:5829`）。
4. **禁止把“装完 exit 0”当安装成功。** 三态见 [`INSTALL`](../install/README.md) §2。
5. **禁止在插件里重启/替换宿主进程。** 原生是应用内装返回 `restart-required` + `restartReason`，由用户重启；自己拉起新宿主 = 接管生命周期（见 [`boot/22`](../boot/22_重启取证-dsh-update-checker.md)）。
6. **禁止把第三方市场判定当作 DSH 语义。** host 的 `pluginManager`/loader 是事实源，市场只是消费者（见 [`install/12`](../install/12_让安装器认你-dsh-origin-plugin.md)）。
7. **禁止给插件发明自带安装器/`.bat`。** 插件只发 bundle、让用户在应用内装；安装器是 shell 的代价（见 [`install/13`](../install/13_三条安装路径与空安装器-dsh-free-models-hub.md)）。

## 6. 为什么这条算"被认可"

不是因为它最方便，而是因为它是**唯一一条机制上对两个面同时成立的**：

1. 应用内安装的服务无 profile 参数 `[DSH]`；
2. 该服务在两面都由同一个 bundle 提供 `[DSH]`；
3. 两面的 profile 名不同（`web` / `desktop`），但服务不感知它 `[DSH]`；
4. CLI 侧相反：`--profile` 必填，且 `desktop` 被专门拒 `[DSH]` `[RUN]`；
5. 所以"CLI 一条通吃"在机制上不存在，文档里写它就必然对一面说谎。

> `[OBS]` **反例校验**：如果将来 DSH 支持"一次装到所有 profile"或 `--all-profiles`，这条结论就退化为"推荐"而不是"唯一"。目前 `dsh plugin --profile` 仍是单选（`selectProfile` 拒绝重复指定，`lib/bin-W6I3O0EG.js:30-33`）。

## 7. 三条判据（可进 checklist）

1. 我的包声明了 `dsh.bundle.patch` 吗？
2. 我的安装说明里，那句"在 Plugins 页装"是否不需要区分 web 与 Desktop？
3. 我写 CLI 命令时，有没有标明它只覆盖 web？
