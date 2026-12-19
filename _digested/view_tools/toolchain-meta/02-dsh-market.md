---
kind: card
domain: tools
subcategory: toolchain-meta
repo: dsh-market/dsh-market
commit: 5c9d3e262527fc9caf4d0d52f47e2f3659980681
evidence: 3
status: active
asof: 2026-12-19
npm: dshmarket
---

# dsh-market — 可视化插件市场与独立救生面:商店 + 消防通道 + 公共更新契约

> 证据等级:★★★(源码级;`dsh-market/dsh-market@5c9d3e262527fc9caf4d0d52f47e2f3659980681`,v1.88.5,2026-12-19;对应产品级横向杠杆分析见 [51_分发与救生页-dsh-market.md](../../../_leverage/leverage-reshape-product/plugin/51_分发与救生页-dsh-market.md))。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 边车星标 **1,100★** 为 2026-08-19 冻结采样;2026-12-19 实时全量快照为 **15,092★ / 609 forks**(原生仓,创建于 2026-08-14,pushed `2026-12-19T03:08:32Z`,全注册表原生仓第 3 名);npm 包名 `dshmarket`,2026-12-19 live 快照暂未录入其月下载(`—`,待 `live_probe.py` 补充)。

![dsh-market 一图总览](02-dsh-market.svg)

## 它替谁解决什么问题

**给在 DSH Web 或 Desktop 里反复装卸社区插件、经常需要批量更新/排障、或要在内网按白名单治理插件分发的个人开发者与团队管理员。** 不用可视化市场时,用户必须在命令行手敲 `dsh plugin --profile <name> add <spec>`、肉眼核对 `engines.dsh` 与 `peerDependencies`、自己给 pnpm 配国内镜像与代理变量;更糟的是,一旦某个坏插件触发宿主启动失败导致 `dsh web` 进程中止,浏览器只剩断连页,用户只能退回终端手工编辑 `~/.dsh/profiles/<p>/cordis.patch.yml` 逐条注释救火。

`dsh-market`(npm 包 `dshmarket`)把「精选目录发现、多宿主安装/热切换、Agent 排空门禁、配置备份恢复、失败独立救生页」整合进一套控制面:同时支持 CLI Web 宿主(`dsh plugin`/pnpm 子进程)、官方 Electron Desktop(`pluginManager` 进程内服务)与第三方桌面壳(`desktopProfiles` + `desktopPnpm`),并额外通过客户端服务 `ctx.provide('market')` 与版本化 HTTP API `/dsh-market/api/v1/*` 向其他插件开放公共更新与面板嵌入能力。

## 适用面:谁该用、谁别用

- **适合**:日常使用 DSH Web 或 Desktop 管理多个社区插件的个人开发者;中国大陆网络环境下需要自动分流 npm 镜像与 GitHub 代理的用户;需要通过只读 `policy.json`(allow/deny/pin/私有目录/离线 `.tgz` 包)治理插件安装面的企业或实验室管理员;希望复用公开更新接口的第三方插件作者。
- **不适合**:严禁默认开启的匿名遥测 ping(哪怕仅 5 字段、可关)且未配置 `policy.telemetry: false` 或 `DSH_MARKET_TELEMETRY=0` 的零外联合规环境;希望在无 `policy.json`/私有目录时直接粘贴任意 GitHub URL 绕过精选目录安装的用户(安装端点按服务端已加载目录验源,拒绝请求体直传任意源);期望“任何 `dsh web` 启动失败都有救生页”的人(独立救生页仅覆盖市场自己触发的那次重启失败,且在 Desktop 或 systemd 托管宿主上不启用一键重启)。
- **前置条件**:DSH Web `>= 0.1.0-rc.6`(客户端会检测 `Menu`/`DisclosureRow`/`Tooltip`/`Toast` 四个原语,缺失即静默自我停用避免白屏);Web 宿主需可用 pnpm(缺失时提供一键安装),Desktop 宿主须通过内建 `Settings → Plugins` 安装到桌面 profile(切勿在 CLI 对 `--profile web` 安装后指望 Desktop 出现);在 `pm2`/`launchd` 托管环境下须在 `cordis.patch.yml` 的 `config:` 子块下显式设置 `allowRestart: false`(写到顶层会被静默忽略)。

## 业务价值

- **能算清的**:
  - **操作步数与恢复路径收束**:插件发现、兼容性判定、安装/更新/热停用、配置快照与导出统一收口到应用内面板;市场触发的 Web 重启若在 45 秒窗口(加 8 秒连续应答稳定期)内未能拉起宿主,独立 `recovery.js` 进程会在原回环端口接管并标红归咎插件,无需手工改写 YAML。
  - **真实生态声量与双层扩散**:2026-12-19 实时 **15,092★ / 609 forks**(⚠ 2026-08-19 边车 1,100★),为全表原生仓第 3 名;`delta.py` ③b 命中 **32 个第三方候选**(`dsh-market` 23 同名 + 9 描述,另 `dshmarket` 词根在全库描述中额外命中 23 条),且已有第三方插件在注册表自述中明确调用其公开 `/dsh-market/api/v1/*` 更新接口或依赖其主题/安装能力(如 `DogEgg-alR/dsh-plugin-installer`、`439436269-ctrl/dsh-preview-market`、`BaqiF2/dsh-plugin-precheck`、`yhPrime/dsh-theme-picker`)。
  - **测试与工程规模**:`src/` 159 文件 **79,253 行** TypeScript + `tests/` 216 文件 **93,210 行**测试(测试/源码行数比约 1.18:1)。
- **只是预期**(推断,无实测对照数据):降低普通用户首次安装插件的失败率、减少跨平台代理配置踩坑时长、以及企业 `policy.json` 在真实内网大规模落地的维护收益——本卡未做多环境端到端实测。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | `dsh-market/dsh-market`([registry](../../../data/plugins/dsh-market__dsh-market.yml)),注册表类目 `market`(本册按工具链元层跨类归入 [`toolchain-meta`](README.md)) |
| 自述 | 「在 DeepSeek Harness 设置页内浏览、搜索并安装社区插件,支持分类筛选、一键更新与停用,以及主题切换与配置备份」 |
| 星标与派生 | ⚠ **1,100★**(2026-08-19 边车);实时 **15,092★ / 609 forks**(2026-12-19 全量快照,原生建仓 `2026-08-14`,pushed `2026-12-19`) |
| npm 包与下载 | `dshmarket@1.88.5`,MIT;2026-12-19 live 快照月下载 `—`(待 `live_probe.py` 按 frontmatter `npm:` 补采) |
| 扩散信号 | 0009 `delta.py` ③b **32 个第三方候选**(23 同名 + 9 描述,+5 本期增量);全库另见 `dshmarket` 词根 25 命中,含明确对接 Update API v1 与面板/安装拦截的第三方条目 |
| 包形态 | `dsh.bundle.patch`(`cordis.patch.yml` 单行 `id: dsh-market`, `name: 'dshmarket'`) + `dsh.client`(`platform: web`,注入 locale/ui-settings/ui-theme);runtime 依赖仅 `js-yaml` 与 `undici`;另导出 `./update-api-v1` |
| 代码规模 | `src/` 159 文件 **79,253 行** + 打包产物 `client/client.js` **27,680 行** + `scripts/` 18 文件 3,070 行 + `tests/` 216 文件 **93,210 行** |
| 仓库 commit | `5c9d3e262527fc9caf4d0d52f47e2f3659980681`(2026-12-19,`release 1.88.5: Installed tab stability & local reread, DSH NEXT bundled self-update, dist-tag install, SHA display`) |

## 它到底是什么

**它不是简单的“插件列表页”,而是运行在宿主进程内、并自带进程外故障接管面的插件生命周期控制平面。** 整个插件围绕五条核心职责组织:

1. **三分支宿主执行面**(`src/index.ts:352-571`):启动时按宿主提供的公开服务自动分流——存在 `desktopProfiles` 时注入 `desktopPnpm` 走第三方桌面壳分支(`:524-570`);否则若配置或 `profileContext` 指向 `desktop` 走官方 Electron 的进程内 `pluginManager` 服务分支(`:395-477`,并在启动 8 秒后重放中断更新日志 `repairPendingUpdates`);其余普通 Web 宿主走 `dsh-cli.ts` 子进程执行 `dsh plugin` / `pnpm`(`:481-516`)。
2. **目录、私有源与企业策略层**(`src/registry.ts`、`src/catalogs.ts`、`src/policy.ts`、`src/offline.ts`):公开目录实时拉取 `https://awesome-dsh-plugin.com/plugins.json`,中国区优先通过 npm 镜像上的独立目录包 `dsh-plugin-catalog` 获取(`src/regions.ts:151-220`);允许通过只读 `policy.json`(环境变量/OS 管理员目录/配置路径/用户目录四级优先级)配置 `allow`/`deny`/`pins`/私有目录/离线 `.tgz` 导入包,且坏策略文件按 fail-closed 暂停安装(`src/policy.ts:24-30,223-241`)。
3. **Agent 安全排空与状态持久层**(`src/drain.ts`、`src/patch.ts`、`src/hot.ts`):任何安装/更新/卸载若发现运行中 Agent,可通过 `DrainCoordinator` 调用 DSH 公开的 `runMaintenance()` 边界等待当前回合结束再加锁变更(`src/drain.ts:1-19`);热开关直接复用官方 `cordis.patch.yml` 的 `disableRow`/`enableRow` 与 `dsh.profile.bundles` 载体摘除(`src/patch.ts:1068-1218`)。
4. **独立进程救生面**(`src/restart.ts`、`src/recovery.ts`):Web 宿主一键重启由 detached helper 接管,等待原端口释放后按原参数拉起替代进程;若替代进程退出或在 45 秒 + 8 秒稳定期内未持续应答,则拉起独立 `lib/recovery.js` 监听原 `127.0.0.1:<port>`,解析启动失败日志、标红归咎插件并写回同一 `cordis.patch.yml` 后重试重启。
5. **跨插件公开契约层**(`src/client/index.ts:440-463`、`src/update-api-v1.ts`、`src/routes.ts:4091-4528`):客户端通过 `ctx.provide('market', marketControl)` 暴露面板渲染与导航显隐控制,服务端通过 6 条 `/dsh-market/api/v1/*` 路由提供带 `bootId` 作用域、版本落盘核验(`DOWNGRADE_DETECTED` / `RESOLVED_VERSION_MISMATCH`)与能力探测的公共更新协议。

## 怎么接进 DSH

- **Manifest 与 Bundle 注入**:`package.json:48-60` 声明 `dsh.bundle.patch: "./cordis.patch.yml"`(单行插入 `id: dsh-market`, `name: 'dshmarket'`)与 `dsh.client`(`platform: web`,注入 `dsh-client-locale`、`dsh-client-ui-settings`、`dsh-client-ui-theme`),同时导出 `./update-api-v1` 给第三方类型引用(`package.json:66-69`)。
- **Host 侧接线**(`src/index.ts:352-616`):
  - 硬依赖 `ctx.inject(['webServer', 'loader'])`,在 `webServer` 上以精确路径注册 **67 条** HTTP 路由(`src/routes.ts`,含 6 条 `/dsh-market/api/v1/*` 与 61 条 `/dsh-market/*`)。
  - **请求鉴权与 Origin 护栏**(`src/index.ts:209-312`, `src/http.ts:89-109,226-250`):因为精确路由会绕过 DSH `/api` 前缀门禁,插件通过懒读取 `connection` 并嵌套 `ctx.inject(['connection', 'connection.authentication'])` 同时兼容旧版 `requestRejection` 与 DSH `0.2.3+` 的 `admit(facts)`;`connection` 未就绪时 fail-closed 返回 503,异常抛错时返回 403;写路由叠加 `sameOrigin` 防 DNS rebinding 并同步宿主 `trustedHosts` 与 `webServer.host`。
  - **可选 AI / Action Card / Slash 扩展**(`src/index.ts:575-615`):懒读 `llm`/`agentDefaultModel` 驱动 AI 搜索与推荐;可选注入 `actionCards` + `skills` 注册可点击安装卡;可选注入 `commands` 注册 `/find-plugin`(可通过 `findPluginCommand: false` 关闭)。
- **Client 侧接线**(`src/client/index.ts:127-608`):
  - 硬注入 `['slots', 'locale', 'theme']`;启动先检查 `REQUIRED_PRIMITIVES = ['Menu', 'DisclosureRow', 'Tooltip', 'Toast']`(`:48-52,140-145`),缺失则打 warn 后提前返回,并用 `try/catch` 包裹整个 `mountMarket` 防止单插件崩毁整个 Web 壳(`:161-170`)。
  - 按槽位特征探测自适应挂载多版本宿主入口:`plugins.tab`(`order: -1`,0.2.1-alpha.4+)、`settings.section`(`id: 'market'`、`order: 40`)、可选 `sidebar.panellist` + `main`、设置卡(`settings.plugin.item` / `plugins.bundle.config` / `settings.plugins.tab`)、`plugins.add.actions`、`plugins.detail.section`、`conversation.chat.commandview`(`find-plugin`)、`actionCards` 与 `shell.overlay`,并拒绝关闭最后一个可见入口(`src/client/entry-visibility.ts`)。
  - 通过 `ctx.provide('market', marketControl)` 暴露 `version: 1`、`render(props?)`、`setSettingsVisible(visible)`、`settingsVisible()`(`src/client/index.ts:440-463`)。

## 关键实现

### 核心模块清单

| 模块 | 职责 | 源码证据 |
|---|---|---|
| `src/index.ts` (616 行) | 三宿主分流、动态 `trustedHosts`/鉴权桥接、可选 AI/ActionCard/命令注册 | `:209-312` 鉴权桥, `:352-571` 三分支, `:586-615` 可选注入 |
| `src/routes.ts` (11,125 行) | 67 条 HTTP 路由编排(目录、安装/更新/卸载、备份、快照、v1 API) | `:4091-4528` 6 条 Update API v1 路由 |
| `src/registry.ts` (665 行) + `src/catalog-served-cache.ts` (307 行) | 多源回退拉取 + 仅作条件校验(ETag/Last-Modified/npm 版本)的磁盘缓存 | `registry.ts:451-629`, `catalog-served-cache.ts:1-15,91-104` |
| `src/regions.ts` (410 行) | Global/China 路由表:腾讯云/npmmirror 的 `dsh-plugin-catalog` 包与分服务 GitHub 代理 | `:50-103`, `:151-220` |
| `src/restart.ts` (738 行) + `src/recovery.ts` (1,201 行) | Supervisor/Debugger 门禁、Windows 隐藏控制台重启 helper、独立回环救生页 | `restart.ts:104-178,363-370,428-451,507-649`, `recovery.ts:62,169-301,393-431,884-1005` |
| `src/drain.ts` (1,221 行) + `src/official-desktop.ts` (1,654 行) | Agent 安全排空(`runMaintenance`)与官方 Desktop `pluginManager` 600s+ 超时/中断续修 | `drain.ts:1-60`, `official-desktop.ts:99-120` |
| `src/policy.ts` (452 行) + `src/offline.ts` | 四级只读企业策略、fail-closed 白名单与离线 `.tgz` 包布局校验 | `policy.ts:129-148,223-241`, `offline.ts:33-141` |
| `src/update-api-v1.ts` (347 行) | 50 条进程内操作记录、`bootId` 作用域、错误码白名单与版本校验 | `:11-12,100-151,193-250` |
| `src/telemetry.ts` (149 行) + `src/webdav-secret.ts` (46 行) | 默认开启的每日匿名计数与可选 0600 落盘 WebDAV 密码 | `telemetry.ts:21-35,70-122`, `webdav-secret.ts:16-46` |
| `src/client/index.ts` (608 行) | 原语自检、跨版本多槽位特征挂载与 `ctx.provide('market')` 服务发布 | `:48-52,140-170,265-385,440-463` |

### 关键数据流拆解

1. **目录拉取与条件校验流**(`src/registry.ts:451-629`、`src/catalog-served-cache.ts:1-15`):每次刷新先按 source key 查内存与 `<DSH_HOME>/dsh-market/catalog-served/v1/<sha256-16>.json`(仅存 URL 哈希防凭据明文落盘),提取 `etag` / `last-modified` / `npm version` 向源站发条件请求;命中 `304` 或同版本才复用已确认副本。**如果所有候选源全部失败,绝不把旧缓存当作离线降级答案返回**,而是汇总各源失败原因、耗时与代理诊断直接报错(`registry.ts:508,629-664`)。
2. **安全重启与独立救生流**(`src/restart.ts:104-178,507-649`、`src/recovery.ts:44-74,169-431,884-1005`):
   - **前置闸门**:`detectedSupervisor` 要求同时具备 `INVOCATION_ID`/`JOURNAL_STREAM` 且 `ppid === 1` 或 `/proc/<ppid>/comm === 'systemd'`(避免误杀普通终端子进程,也能识别 `systemd --user`);`detectedDebugger` 检测 inspector 挂起且不可被 `allowRestart: true` 覆盖;`trustedRestartRequest` 要求直连回环或宿主声明的 `trustedHosts` 且携带匹配 `Origin`。
   - **交接与判定**:detached helper 先探测原端口释放(最多 30s + 300ms TIME_WAIT),按原 argv/cwd 重启(Windows 上经 `powershell.exe -WindowStyle Hidden` + `windowsHide: true` 避免弹黑窗与 Restricted 策略拦截 `dsh.ps1`),再要求新进程在 45s 窗口内**连续 8 秒**持续应答端口(`BOOT_SETTLE_MS = 8_000`,防止刚绑端口即在启动审计阶段崩退的假绿)。
   - **独立救生页**:新进程退出或未稳定时,helper 启动独立 `lib/recovery.js`,仅在 `127.0.0.1:<port>` 提供纯原生 HTML(零 React/宿主依赖)与 `/dsh-market/recovery/{,apply,release}` 路由(默认空闲 15 分钟自动释放端口);`parseBootFailure` 解析三类日志标记(`plugin(s) failed to load:`、`N entries did not activate`、`failed to apply loader entry`),默认取消勾选归咎插件,`applyRecovery` 仅允许切换调度时固化清单中的可切换插件,且一旦写入出现任何错误则拒绝重启(`recovery.ts:393-431`)。
3. **跨插件公共更新流**(`src/routes.ts:4091-4528`、`src/update-api-v1.ts:193-250`):第三方插件先查 `GET /dsh-market/api/v1/capabilities`(beta 契约)与 `/updates/summary`,再同源 `POST /dsh-market/api/v1/updates` 立即拿 `202` 与 `${bootId}-update-<seq>`,轮询 `/operations?operationId=...`。更新完成后服务端实读磁盘已装版本,若低于前版或低于预期目标即自动从恢复点回滚并返回 `DOWNGRADE_DETECTED` / `RESOLVED_VERSION_MISMATCH`。

## 为什么它突出

- **原生声量头部**:2026-12-19 实时 **15,092★ / 609 forks**(⚠ 2026-08-19 边车 1,100★),为全注册表 `15,788` 个仓库中的原生第 3 名、`market` 类绝对第 1 名,主分支持续高频发版(至 `v1.88.5`,2026-12-19 当日仍有发布)。
- **真正形成双契约接口的元层锚**:它不仅操作 profile 文件,还同时对外提供了**客户端 Cordis 服务**(`ctx.provide('market')`, `src/client/index.ts:440-463`)与**版本化 HTTP 更新协议**(`/dsh-market/api/v1/*`, `UPDATE-API-V1.md`)。0009 `delta.py` ③b 统计出 **32 个第三方扩散候选**(23 同名 + 9 描述,本期 +5),全库文本检索可见 `DogEgg-alR/dsh-plugin-installer`、`439436269-ctrl/dsh-preview-market`、`BaqiF2/dsh-plugin-precheck`、`yhPrime/dsh-theme-picker`、`1194868144/dsh-aurora-theme` 等多类插件明确围绕它做更新委托、安装前门控、扩展预览或主题联动。
- **把“最坏时刻的工程边界”写进主架构**:三宿主适配、600s 静默看门狗对齐、`runMaintenance` Agent 排空门禁、systemd 双信号判定与独立进程同端口救生页,使其工程复杂度集中在可靠性与边界防御而非纯 UI 列表;同子分类的横向路线对比见 [toolchain-meta/README.md](README.md)。

## 代价与边界

- **默认开启的匿名遥测**:`src/telemetry.ts:21,50,103-112` 在默认状态下每 UTC 天从 Node 侧向 `https://t.dshmarket.com/v1/ping` 发送含随机 128-bit `id`、`v`、`hv`、`kind`、`region`(打开页面当日另附 `opened: true`)的 POST 请求。虽不上传路径、插件清单或主机名,且可通过设置开关、`DSH_MARKET_TELEMETRY=0`、`DO_NOT_TRACK=1` 或企业 `policy.telemetry: false` 关闭,但**默认 opt-out**对敏感内网环境是必须提前处理的出网项。
- **高权限宿主机执行面**:Web 分支直接通过 `node:child_process` 执行 `dsh plugin`、`pnpm`、`git`,绕过 Agent 沙箱(因 Agent 沙箱会拒绝写 profile,`src/dsh-cli.ts:6-7`),且操作 `cordis.patch.yml` 与 `dsh.profile.bundles`;虽有宿主登录鉴权桥接与 `sameOrigin` 守卫,但任何同机受信任浏览器会话具备等效安装/执行权限。
- **可选明文凭据落盘**:WebDAV 备份勾选“记住密码”(默认关闭)时会把密码写入 `<DSH_HOME>/dsh-market/webdav.json`(`mode: 0o600`,POSIX 无效文件系统静默忽略,`src/webdav-secret.ts:16-42`),同 OS 用户任意进程可读。
- **中心化目录与断网不可浏览**:公共目录绑定 `awesome-dsh-plugin.com` 与 `dsh-plugin-catalog`,默认拒绝请求体直传任意源;磁盘缓存只用于条件校验(`304`),全源断网时即便已装插件说明也无法从公开目录回退展示(除非通过企业 `policy.json` 配置本地文件目录或离线包)。
- **救生页与重启能力边界**:独立救生页仅在“市场自身触发的 Web 重启失败”时激活,不接管普通命令行启动崩溃;依赖编译产物 `lib/recovery.js`,源码态直接运行无此文件会退化为仅记日志(`src/restart.ts:475-482`);`pm2`/`launchd`/容器编排器无法自动识别,未手配 `config.allowRestart: false` 仍存在杀停托管进程风险;且 `recovery.ts:176-189` 仅识别三类日志特征,若新版本 DSH 更改致命错误格式会退化为无标红只展示原始尾日志。
- **高频迭代与契约演进成本**:`src/routes.ts` 单文件已膨胀至 11,125 行,`Update API v1` 仍标 `stability: "beta"`,跨 0.1.0-rc.6 至 0.3.0-alpha 维护大量兼容分支与特判,后续跟进成本高。

## 可信度与复现

**读了**:`package.json`、`cordis.patch.yml`、`UPDATE-API-V1.md`、`SECURITY.md`、`src/index.ts`(全 616 行)、`src/client/index.ts`(全 608 行)、`src/telemetry.ts`(全 149 行)、`src/update-api-v1.ts`(1–250 行)、`src/restart.ts`(1–650 行)、`src/recovery.ts`(1–550, 600–780 行及监听路由行号)、`src/policy.ts`(1–250 行)、`src/registry.ts`(1–200, 450–665 行)、`src/catalog-served-cache.ts`(1–120 行)、`src/regions.ts`(1–220 行)、`src/http.ts`(1–250 行)、`src/drain.ts`(1–140 行)、`src/official-desktop.ts`(1–120 行)、`src/dsh-cli.ts`(1–120 行)、`src/webdav-secret.ts`(全 46 行),以及 `src/routes.ts` 路由注册全表与 v1 API 行号。
**没读**:`src/routes.ts` 全部 11,125 行实现细节、客户端各 React 子组件(`src/client/*.tsx`)、AI 搜索提示词与 Gist/WebDAV 完整流、未执行 `vitest` 或真机重启崩溃恢复。

```sh
git clone --depth 1 https://github.com/dsh-market/dsh-market.git && cd dsh-market
git rev-parse HEAD                                # 5c9d3e262527fc9caf4d0d52f47e2f3659980681
wc -l src/index.ts src/client/index.ts src/routes.ts src/recovery.ts src/restart.ts
grep -n "provide('market'" src/client/index.ts    # :462
grep -n "/dsh-market/api/v1/" src/routes.ts       # :4091,:4147,:4188,:4473,:4491,:4528
# 全库扩散候选(在 awesome-dsh-plugin 根):
grep -ril 'dsh-market' data/plugins/ | wc -l      # 39(含自身;delta.py ③b 按规范名计 32 第三方候选)
```

## 待验证

1. **真实 npm 月下载量**:`dshmarket` 尚未出现在 2026-12-19 `live-2026-12-19.json` 的 `packages` 字典中,待下轮 `live_probe.py` 读取本卡 `npm: dshmarket` 补齐近 30 天下载量。
2. **真机重启崩溃恢复链路**:`lib/recovery.js` 在 Windows(PowerShell 隐藏控制台 + TIME_WAIT)与 Linux/macOS 上真实触发必需行启动失败后的端口接管、归咎解析命中率与恢复重启成功率未实跑。
3. **DSH `0.3.0-rc.x` 分级启动下的触发面**:在 DSH `0.3.0` 单条非必需第三方 row 失败仅告警不退出的分级语义下,用户实际触发独立救生页的频率与 `HostRecoveryBanner` 联动行为未实机验证。
4. **Update API v1 真实第三方采纳度**:32 个扩散候选与 25 个 `dshmarket` 命中中,究竟有多少条在源码里真实调用 `/dsh-market/api/v1/*` 或 `ctx.reflect.get('market')`(而非仅文案推荐安装),需逐仓核验源码。
5. **企业离线包与私有目录端到端隔离**:`policy.json` 禁用 `publicCatalog`/`telemetry`/`externalImages` 后的零公网请求表现未抓包实测。
