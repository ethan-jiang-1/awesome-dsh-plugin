---
title: "TRAPS · 照抄就中招的二十二条"
domain: lifecycle
kind: guide
positioning: "从 25 张产品卡、15 张阶段样本（另有 1 张反例）、隔离实测与 Sync 0007–0009 抽出的 22 种失败形态：症状、机制、反例、修法。"
read_when: "发布前自查；或排查“明明装好了却不对”的问题。"
status: living
updated: 2026-12-19
budget: 230
---
# 照抄就中招

> 每条都给**反例**。没有反例的提醒没人记得住。

## 1. 装完 `exit 0`，功能不在

**症状**：安装成功、重启、界面里没有你的东西。
**机制**：包没声明 `dsh.bundle.patch`，只算普通依赖，不进 `dsh.profile.bundles`。
**反例**：实测装一个无 `dsh.bundle` 的包——**退出码 0**，只一句 stderr `declares no dsh.bundle — installed as a plain dependency, not a profile layer` `[RUN]`。
**做法**：把"能在 `--dump-config` 里看到自己的行"写进发布验收。

## 2. 用 CLI 在 Desktop 上装

**症状**：提示安装成功，App 里没有。
**机制**：Desktop 有两种——保留名 carrier 用它自己 home 下的 `profiles/desktop`（默认 home 才是 `~/.dsh`，官方 home 未公开）；社区壳（dsh-desktop）用 `userData/harness/profiles/web`。CLI 的 `--profile web` 写当前 home 的 `profiles/web`（默认 `~/.dsh`），两种都不命中。
**反例**：产品线 `51` 卡已量到“报告成功但不出现” `[CARD]`；社区壳的 home/profile 见 `[SRC-TARGET]` `dataelement/dsh-desktop@1a6212e`（`index.ts:1567`、`harness-runtime.ts:256`）。
**做法**：安装说明只写应用内装；写 CLI 的必须标“仅 `dsh web`”，并说明社区壳的 `DSH_HOME` 不同。

## 3. 把 `--profile desktop add` 写进文档

**症状**：用户照抄，得到 `error: profile "desktop" is managed exclusively by the Electron application`。
**机制**：CLI 对 `desktop` 双门禁闭（启动与 `plugin` 都给拒），只有 Electron carrier 用程序化开关能进。
**反例**：`[RUN]` 实测两次都被拒（E2 + `0.3.0-rc.4` E30）；`lib/bin-W6I3O0EG.js:35,111,118` `[DSH]`。
**做法**：永远不要在文档里给这条命令。

## 4. 用 home 层给所有 profile "供货"

**症状**：`--dump-config` 里有这行，启动后功能没有。
**机制**：`$DSH_HOME/cordis.patch.yml` 只改行、不改依赖；该 profile 没装这个包就 import 不到。
**反例**：`[RUN]` 启动报 `ERR_MODULE_NOT_FOUND … imported from profiles/web/`，且**服务照常起来**。
**做法**：home 层只用来覆盖已存在的行；分发给每个 profile 各自装。

## 5. 以为"启动全有或全无"

**症状**：按这个假设设计救生逻辑，结果用户遇到的是"应用能开、功能没有"，而不是"起不来"。
**机制**：单个 row 的导入失败被隔离成 `warning: N entry did not activate`，进程继续。
**反例**：`[RUN]` E8——报错同时服务照常监听并打印 URL。
**做法**：按三级描述失败（bundle / row / 整体），并给"静默缺失"一条自检路径。

## 6. 装完不重启，以为已生效

**症状**：开发时改了包，页面没变，怀疑插件没写对。
**机制**：CLI 安装是另一个进程，**宿主不知道**；应用内装才会给 `restart-required`。
**反例**：`[RUN]` 运行中装 bundle，同一进程再取首屏，`__DSH_BOOT__` 里没有新模块；宿主 stderr 静默；重启后才出现。
**做法**：CLI 场景写明"重启"；不要写"装完刷新即可"。

## 7. 版本门只写在 README 里

**症状**：README 写"支持 0.2.x"，一台机器装得上、另一台直接判不兼容；或坏版本也照装进来。
**机制**：宿主只读 manifest——有 `engines.dsh` 就只看它，没有才回落到 `@deepseek-ai/dsh*` peer 范围 `[DSH]`（`dsh-app-boot/lib/index.js:1426-1482`）。`dsh.compatibility.*` 是给市场、CI 与安装证据看的元数据，`0.3.0-rc.4` 仍不读它。
**反例**：产品册 `31_驾驶舱` 同时写 `engines.dsh` 与 `dshReleases`，其 memo 已复核宿主内没有任何读取 `dshReleases` 的代码 `[CARD]`——把 `dshReleases` 当第二道门是误读。
**做法**：manifest 里写 `engines.dsh`（或精确的 DSH peer 范围），README 的范围只作说明；说"某条门已生效"必须带宿主版本。

## 8. 把首启交给 `welcome-notice`

**症状**：web 上有欢迎语，Desktop 上没有，且没有任何报错。
**机制**：那一步在 Desktop 里**根本不注册**（`if (!('dshDesktop' in globalThis))`）。
**反例**：`[DSH]` `dsh-client-ui-settings-models/lib/client.js:20`（`const nativeShell = 'dshDesktop' in globalThis`）。
**做法**：首屏不要依赖单个 step；必须依赖时给 Desktop 分支。

## 9. 把 localStorage 当配置的家

**症状**：换一个面、换一个浏览器、换一个端口，设置全没了。
**机制**：localStorage 绑 origin；`dsh web` 的端口每次都可能是新的（`--port 0`）。
**反例**：产品线 `11`、`12` 都把布局状态放在 localStorage `[CARD]`——它们能接受，因为丢掉只是布局。
**做法**：**布局可以丢，配置不能丢**；配置进 settings 或自己的文件。

## 10. 把 `--dump-config` 里有这行当成"装好了"

**症状**：dump 看起来完美，启动就是不行。
**机制**：dump **不 import 模块**，只合成补丁栈。
**反例**：`[RUN]` E7 与 E8 是同一份配置的两种结局。
**做法**：验收加一步**真启动**，并读 stderr 有没有 `did not activate`。

## 11. 在 `inject` 里写"可选依赖"

**症状**：插件明明装了，启动摘要说 `1 entry did not activate`，理由是 `pending (waiting for service: optional)`。
**机制**：Cordis 的 `Inject` 只有两种形式——数组，或"服务名 → 拦截配置"的对象；**对象里的每个键都是必需服务**，没有"可选"这个开关。
**反例**：`[RUN]` 把 `inject` 写成 `{ optional: ['webServer'] }`，宿主去找名为 `optional` 的服务，行停在 pending；改成数组后同一份代码立刻生效。
**做法**：可选依赖不写进 `inject`——用 `ctx.inject([...], callback)` 延迟注册，或运行时 `ctx.get('webServer')` 取并判空。

## 12. 改了包、重装了、跑的却还是旧的

**症状**：修好的代码没生效，日志行为跟改之前一模一样，怀疑构建坏了。
**机制**：用 `file:` 装**同名同版本**的 tarball 时，pnpm 认的就是"这个名字+版本"，不会因为文件内容变了就重装。
**反例**：`[RUN]` E18——把 `inject` 改对、重新 `pnpm pack` 出**同名同版本**的包、`dsh plugin add` 返回 0，启动仍旧是旧的 `pending` 行为；把版本升到 `0.0.2` 才生效。
**做法**：每次改包都升版本号再打包；或者 `remove` 后重装。验收时看的是运行时行为，不是退出码。

## 13. `apply()` 返回值被当成 effect

**症状**：插件装上后 DSH 直接起不来，报 `TypeError: Invalid effect`，堆栈指向 loader，看不出是哪个插件。
**机制**：cordis 把 `apply()` 的返回值当 effect 消费；返回普通对象（比如想"声明一下自己是谁"）就抛错。
**反例**：`[SRC-TARGET]` `dsh-origin-plugin@2.7.3` `index.js:80` 显式 `return void 0`，并在 `:76-79` 注明是 issue #1、DSH ≥0.1.5 必现。
**做法**：`apply` 只做副作用、**不返回值**；插件描述走单独 export。验收时真启动一次，别只看装成功。

## 14. README 里的安装器/脚本不在包里

**症状**：照 README 跑 `install.bat` 或 `npm run install:bundle`，报找不到文件；而仓库里一切正常。
**机制**：`package.json` 的 `files` 白名单只列了 `lib/` 与 patch，脚本目录没进包。**装的人拿不到,写的人永远发现不了。**
**反例**：两条独立样本同一个错——`[SRC-TARGET]` `@wenaixi/cfbridge@0.13.2`（`files` 9 项无 `scripts/`，五条 npm scripts 全指向它）；`dsh-free-models-hub@0.3.1`（README 三条 `.bat`，tarball 7 个文件里一个没有）。
**前提**：首选不要自带安装器——插件走 `dsh plugin add` + 应用内装；只有 shell/仓库脚本才谈 `files` 白名单。
**做法**：打包后看 `npm pack --dry-run` 清单，再**逐条执行 README 里写的命令**；把"命令存在性"写进发布检查（[`CHECKLIST`](./CHECKLIST.md) 装段）。

## 15. 隔离环境里装插件，不代表它只碰隔离目录

**症状**：在临时 `DSH_HOME` 里装好插件、启动，以为一切都在沙盒内；实际上插件读写了你的真实 home。
**机制**：`DSH_HOME` 只决定**profile 与宿主数据**的位置；插件自己配置里的绝对路径（状态文件、名单、审计、备份目录）**不会跟着变**。
**反例**：`[RUN]` `dsh-isolation-gate@1.13.7` 在隔离 profile 下回显的默认路径是 `~/.agents/门禁-授权.json`、`~/.agents/门禁-名单.txt`、`~/.dsh/dsh-isolation-gate/access-log.jsonl`，备份目录还是硬编码的 `D:\回收站\门禁-名单改前`——**四条里三条在真实 home，一条是 Windows 专用**。
**做法**：测任何插件前，先读它 patch 里的路径配置，用 `--patch` 覆盖到隔离目录；测完核对真实 home 的目标文件**是否被创建或修改**（本次核对：均未被创建）。

## 16. 刚发 npm 24 小时内，跑 `dsh plugin add <pkg>` 装不到最新版

**症状**：刚 `npm publish` 新版，马上 `dsh plugin --profile web add <pkg>`，退出码 0，跑的却是昨天的旧版（新包甚至装不进）。
**机制**：DSH 内置 pnpm 11 默认启用 24 小时发布冷却期（`minimumReleaseAge`），不带版本号时静默解析到发布满 24h 的最新版。
**反例**：`[DOC]` `contributing.md:112`（2026-12-03 实测于 DSH `0.2.2-rc.5` / pnpm `11.28.5`）——`dsh-mobile-plugin` 落到 `0.5.153`（25.00h）跳过 `0.5.154`（22.14h）；`dsh-agent-compare` 落到 `3.4.1`（84.5h）跳过 `3.6.1`（23.23h）。
**做法**：发版 24h 内验证或给早期用户命令时，必须钉精确版本号：`dsh plugin --profile web add <pkg>@1.2.3`。

## 17. 原生构建依赖（如 `node-pty`）污染整个 profile 的后续安装

**症状**：装过一个带原生构建脚本的插件后，不但它自己报 `ERR_PNPM_IGNORED_BUILDS` 退出 1，之后在同一 profile 里装任何毫不相干的纯 JS 插件也全部报同样错误。
**机制**：pnpm 11 把未批准构建脚本的依赖记录留在 profile 依赖树中，阻止后续一切安装；且 pnpm 11 已弃用并**静默忽略旧键 `onlyBuiltDependencies`**，改认 `allowBuilds`。
**反例**：`[DOC]` `contributing.md:114`（2026-12-03 实测）——装入 `node-pty` 类依赖后，同一 profile 内 10 个无关包 **10/10 安装失败**，而这 10 个包在全新 profile 全部成功。
**做法**：在 profile 的 `pnpm-workspace.yaml` 合并写入 `allowBuilds: { node-pty: true }`（不要写 `onlyBuiltDependencies`，也不要重复开键）；对需要原生构建的插件，优先发布预构建 `tarball` 避免让普通用户改 workspace 文件（Sync 0009 已有 2,840/16,390 = 17.3% 采用 `tarball`）。

## 18. Release `tarball` 漏 `-w` 或把版本号写进 `/releases/latest/download/`

**症状**：给用户 `dsh plugin --profile web add <tarball>` 在 workspace 根直接报错；或今天还能装，发完下一个 Release 后地址立刻 404。
**机制**：DSH profile 目录本身是 pnpm workspace 根，安装 URL tarball 必须显式加 `-w`；而 `/releases/latest/download/pkg-1.0.0.tgz` 中的 `latest` 会在发版后重定向到新 tag，新 tag 下找不到旧带版本号文件名。
**反例**：Sync 0007 `scripts/build-site.mjs` `releaseTarballCmd()` 专门补齐 `-w`；`site/guides-content.mjs:954` 记录动态 `latest` + 版本号文件名 404 陷阱。
**做法**：命令统一写成 `dsh plugin --profile web add -w "<tarball>"`；URL 二选一——固定 tag 路径（`/releases/download/v1.0.0/pkg-1.0.0.tgz`）或无版本号稳定资产名（`/releases/latest/download/pkg.tgz`）。

## 19. 把 `npm publish` 回显成功当可装（`npmmirror` `0.0.0-stage` 坏包）

**症状**：作者本机 `npm publish` 成功就发公告，国内用户安装却报 `ERR_PNPM_TARBALL_EXTRACT … Invalid checksum for TAR header`。
**机制**：新包发布时可能短暂留下 `0.0.0-stage` 空占位版；国内默认镜像 `registry.npmmirror.com` 可能数小时内持续把 `0.0.0-stage` 当作 `dist-tags.latest`。
**反例**：`[DOC]` `contributing.md:188-190`（2026-11-23 实测）——上游 `latest` 已是 `0.1.0` 数小时，镜像仍指 `0.0.0-stage`，包代码尚未运行即解压报错。
**做法**：发版验收标准不是 publish 回显，而是核验 `dist-tags.latest` + `dist.tarball` 可下载 + 干净 profile 实装；若镜像滞留占位版，执行 `curl -X PUT https://registry.npmmirror.com/<name>/sync` 等待数分钟再核。

## 20. `cordis.patch.yml` 写 `disabled: !!js !expr` 引发 YAML 双 tag 崩溃

**症状**：想在缺环境变量时禁用 MCP 行，写了 `disabled: !!js !process.env.TREG_TOKEN`，结果整个 profile 启动解析失败。
**机制**：YAML 语法把紧跟在 `!!js` 后且以 `!` 开头的表达式读成第二个 tag 属性，直接报 `duplication of a tag property`。
**反例**：`[SRC-TARGET]` `superdesigndev/treg@8f9d28d` `dsh/cordis.patch.yml:23-28` 与契约测试 `tests/test_plugin.py:315-333` 专门禁止 `!!js !` 开头。
**做法**：统一写成显式比较 `disabled: !!js (process.env.TREG_TOKEN ?? '') === ''`；并记清 `!!js` 在启动期求值，补齐环境变量后需重启 DSH。

## 21. 子进程 / MCP 插件指望自动继承 API Key 或把 OAuth 塞静态 config

**症状**：宿主环境里明明配好了 `ANTHROPIC_API_KEY` / `DEEPSEEK_API_KEY` / `DSH_*`，拉起的 stdio MCP 子进程却全报缺密钥；或用官方 `dsh-mcp-client` 接 OAuth 服务，令牌一过期就全员 401。
**机制**：`dsh-subprocess` 默认经 `SENSITIVE_ENV_PATTERN = /KEY|PASSWORD|SECRET|TOKEN/i` 与 `scrubbedParentEnv()` 剥离敏感变量及全部 `DSH_*` `[DSH]`（`dsh-subprocess/lib/index.js:102,120`）；而 `dsh-mcp-client` 的 HTTP transport 只发静态 headers、无 `authProvider`。
**反例**：`[SRC-TARGET]` `Q00/ouroboros@c0a64b7`（`cordis.patch.yml:80-86`）被迫逐个显式写 `!!js process.env.X ?? ''` 并在 CI 用契约测试钉死；`yikart/AiToEarn@5c327587`（`lib/mcp.js:4`、`lib/index.js:19,148-172`）因令牌会刷新放弃 `dsh-mcp-client`，改用自管客户端 + 15 秒轮询 `~/.aitoearn/oauth.json` mtime 实现免重启热重同步。
**做法**：静态密钥在 patch `env:` 用 `!!js process.env.X ?? ''` 按最小名单显式转发；会过期刷新的 OAuth 凭据走独立客户端 + `0600` 令牌文件热重同步（并在文档写明令牌明文落盘位置）。

## 22. HTTP 路由只写 `auth: "required"` 却不锁 `engines.dsh >= 0.2.3`

**症状**：作者给 `ctx.webServer.register(...)` 加上 `auth: "required"` 以为已安全，目录审核却仍要求保留“未鉴权 HTTP 路由”风险披露，旧版宿主用户依然可被任意浏览器网页跨站调用本地接口。
**机制**：DSH `0.2.3+` / `0.3.0` 的 `dsh-host-webserver` 支持原生路由准入（默认 `auth ?? "required"`，`dsh-host-webserver/lib/index.js:653-675` `[DSH]`），但 **`<=0.2.2` 直接忽略 `WebRoute.auth` 字段**；且手写 `Host`/`Origin` 校验不等于宿主鉴权。
**反例**：`site/guides-content.mjs:866-908` 明确记录该版本陷阱；Sync 0009（`edb224dca`）全库仍有 **1,030 / 16,390（6.28%）** 条目带 HTTP 无鉴权披露。
**做法**：需兼容 `<=0.2.2` 时，在每条路由入口 fail-closed 调 `connection.requestRejection(req)` / `connection.admit(req)`（缺失 `connection` 一律返回 403），或内部前端接口改用 `ctx.connection.fetch.register(...)`；仅面向新版才单用 `auth: "required"` 并同时在 `package.json` 锁死 `engines.dsh: ">=0.2.3"`，发新包到真实安装源后再申请移除披露。
