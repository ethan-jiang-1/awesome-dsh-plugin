---
kind: card
domain: browser
subcategory: automation-bridge
repo: Tencent/BrowserSkill
commit: e311bc6d8d057e08551ef2efde761b9c17e96968
evidence: 3
status: active
asof: 2026-12-19
npm: @wxg-prc-cpg/browser-skill-dsh-plugin
---

# browserskill — 薄 Skill 壳 + Windows 前台守护:把 `bsk` Rust 守护与独立 Agent Window 接进 DSH

> 证据等级:★★★(源码级;`Tencent/BrowserSkill@e311bc6d8d057e08551ef2efde761b9c17e96968`,2026-12-18,插件位于 `packages/dsh-plugin-browserskill/`)。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 星标 **11,156★*** / **839 forks** 为 **2026-12-19 全量实测快照**(`stars-2026-12-19.json`),属**跨宿主主项目**(`pre-dsh-host`,2026-06-22 建仓,同时服务 Claude Code / Codex / Cursor / OpenClaw / DSH);2026-08-19 边车无记录(该条目于 2026-08-21 PR `#2520` 首次入册);npm 包 `@wxg-prc-cpg/browser-skill-dsh-plugin` 已在 `package.json` 声明公开发布,实时月下载待首轮 `live_probe.py` 补探(当前记 `—`)。

![BrowserSkill 架构总览](01-browserskill.svg)

## 它替谁解决什么问题

需要让 Agent 操作企业内网后台、电商卖家中心、云控制台或需要真实登录态的网站,同时不想被打断正在浏览的标签页的桌面开发者与业务运维人员。传统的笨办法有三种:一是手工切窗口复制页面数据贴回对话框;二是用无头 Playwright 重写脚本,每次都要重新登录、过验证码或同步 Cookie;三是在 Windows 的 Electron/DSH Desktop 里直接跑外部守护进程 CLI,第一次调用就因为 Windows Job Object 禁止进程脱离(`os error 5`)而启动失败,每次都要自己另开一个终端窗口挂着 `bsk daemon start --foreground`,手滑关掉终端窗口所有浏览器会话当场中断。

这个插件在 DSH 侧把安装、技能注入与 Windows 守护生命周期三件脏活打包:首次调用 `/browser-skill` 若本机没装 `bsk` 或版本落后,直接在技能文本顶部注入升级/安装命令;启动时自动把 `~/.local/bin` 补进宿主 `PATH` 使装完立即生效不重启;在 Windows 宿主下由长生命周期 Cordis 插件进程亲自托管隐藏控制台的前台 `bsk daemon`,并与后台独立 **Agent Window** + `DSH_SESSION_ID` 隐式会话隔离衔接。

## 适用面:谁该用、谁别用

- **适合**:已使用 Chrome/Edge(Chromium ≥ 125)或 Firefox(≥ 153)、日常保留登录态且允许 Agent 在独立后台 Agent Window 中并行执行网页任务的个人与团队;跨多个 Agent 宿主(同时用 DSH、Claude Code、Codex、Cursor)希望共用同一套 `bsk` 命令和扩展的开发者;以及被 Windows Electron Job Object `os error 5` 困扰的 DSH Desktop Windows 用户。
- **不适合**:禁用了 Shell 执行工具(`bash`)的受限 DSH Profile(本插件不注册原生 `ctx.tools`,执行依赖 Shell 调 `bsk`,受限 Profile 需改走 `bsk mcp` 接 `@deepseek-ai/dsh-mcp-client`);不允许在公司浏览器安装请求 `<all_urls>` 与 `debugger`(CDP)权限扩展的强合规终端;以及要求全部网页访问必须走无状态纯 HTTP、严禁接触用户本地 Profile 的环境。
- **前置条件**:执行 `dsh plugin --profile web add @wxg-prc-cpg/browser-skill-dsh-plugin`;允许本机联网从 GitHub Releases 下载预编译 `bsk` 二进制(`install.sh`/`install.ps1`,无 `sudo` 落入 `~/.local/bin`);并在 Chrome Web Store / Edge Add-ons 或 Firefox 手动安装并启用 BrowserSkill 扩展(再跑 `bsk doctor` 确认握手)。

## 业务价值

- **能算清的**:
  - 技能上下文零额外常驻开销:当本机 `bsk` 已装且版本达标时,`buildDshSkillContent` 原样返回精简版 `SKILL.md`(35 行),不注入任何工具 JSON Schema(`src/skill.mts:49-71`);
  - Windows DSH Desktop 免去手动开常驻终端窗口:插件自动托管 `bsk daemon start --foreground --daemon-idle 24h`(`src/daemon.mts:32,354-366`),把默认 10 分钟空闲退出延到 24 小时并隐藏控制台窗口;
  - 多会话/子 Agent 并发免手动传 `--session`:Rust 守护进程直接识别 `DSH_SESSION_ID` 映射为 `agent:dsh:<id>` 隔离作用域(`crates/bsk-cli/src/daemon/scopes.rs:33-39,68-72`);
  - 跨宿主零重复学习:插件自身仅 **1,616 行** TS/JS 胶水,复用上游 **95,949 行** Rust `bsk-cli` 与 **248,692 行** MV3 扩展的全部能力。
- **只是预期**(推断,无实测数字):通过 `&&` 命令链与 `@vom-diff 1` 增量文本观察减少模型轮次与 Token 消耗;通过独立 Agent Window 减少人机抢焦点干扰。

## 一屏事实

| 项 | 值 |
|---|---|
| 注册表条目 | `Tencent/BrowserSkill#dsh-plugin-browserskill`([registry](../../../data/plugins/Tencent__BrowserSkill--packages-dsh-plugin-browserskill.yml)),`browser` 类(2026-08-21 PR `#2520` 首录) |
| 注册表自述(⚠ 已漂移) | 「通过原生浏览器工具控制可见的 Chrome 和 Edge Agent Window……和 Web UI 实时观察浮层」(实测 `v0.7.1` 已改为纯 Skill + `bsk` CLI 守护架构,无原生 `ctx.tools` 与 Web UI 浮层) |
| 星标 / 分叉 | **11,156★*** / **839 forks**(2026-12-19 全量实测快照;主仓建于 2026-06-22,`pre-dsh-host`,最近 push `2026-12-18`) |
| npm / 下载 | `@wxg-prc-cpg/browser-skill-dsh-plugin` v`0.7.1`,MIT,公开 npm(`publishConfig.access: public`);实时月下载 `—`(待 `live_probe` 首探) |
| 包形态 | `dsh.bundle.patch` 指向 5 行 `cordis.patch.yml`;含 `bin.bsk-dsh-install`(`./bin/install-bsk.mjs`);peer 仅 `@deepseek-ai/cordis ^4.0.2` 与 `@deepseek-ai/schemastery ^3.18.2` |
| 代码规模 | DSH 插件 **1,616 行**(5 个 `src/*.mts` 共 1,201 行 + `bin/install-bsk.mjs` 347 行 + `scripts/build-bundle.mjs` 68 行;另含 1,072 行 Vitest 测试);主仓 Rust `crates/bsk-cli/src/` **95,949 行** + 扩展 `apps/extension/src/` **248,692 行** |
| 仓库 commit | `e311bc6d8d057e08551ef2efde761b9c17e96968`(2026-12-18,`Merge pull request #927 from Tencent/release/0.7.1`) |
| 证据等级 | ★★★(源码级,2026-12-19) |

## 它到底是什么

**源码实测推翻了注册表旧自述:在 `v0.7.1` 中,`@wxg-prc-cpg/browser-skill-dsh-plugin` 已不再注册任何原生 `ctx.tools` 或 Web UI 浮层,而是一层 1,616 行的「Skill 注入 + PATH 自愈 + 按需 CLI 安装 + Windows 前台守护监管」薄胶水。**

`packages/dsh-plugin-browserskill/src/index.mts:1-11` 在头注释中直接挑明了架构取舍:浏览器执行完全复用其他所有 Agent 宿主(Claude Code / Codex / Cursor / OpenClaw)使用的同一套 `bsk` CLI + Rust 本地守护进程 + MV3 浏览器扩展栈。真正的执行重活分布在两处仓内大模块:

1. **本地 Rust CLI 与守护进程(`crates/bsk-cli/`,95,949 行)**:通过本地 IPC 接 CLI 命令,再经 `ws://127.0.0.1:52800` 与浏览器扩展通信(`protocol_version: 2.1`, `min_compatible_protocol: 2.0`,`apps/extension/src/transport/generated/manifest.json:4-5`),负责 `DSH_SESSION_ID` 隐式作用域隔离、动作队列、Intent WAL、VOM 差分缓存与本地 HMAC/远端 TLS Bearer 对端鉴权;
2. **WXT MV3 浏览器扩展(`apps/extension/`,248,692 行)**:支持 Chromium ≥ 125(Chrome/Edge,使用 `debugger` CDP 驱动)与 Firefox ≥ 153(默认零静态 content script 的 Standard Extension Mode,按需重启进入 WebDriver BiDi Enhanced Mode,`apps/extension/wxt.config.ts:41-44,78-130`),提供后台独立 **Agent Window**、显式借用用户标签页(`bsk tab borrow`)、VOM 观察、结构化抽取、网站调试抓包与静默 MP4 任务录屏。

## 怎么接进 DSH

- **Bundle Patch**(`packages/dsh-plugin-browserskill/cordis.patch.yml:1-5`):极简 5 行,仅 `insert` 一条 `id: browserskill`、`name: "@wxg-prc-cpg/browser-skill-dsh-plugin"`,无硬编码配置,且对宿主零侵入(peer 只声明 `@deepseek-ai/cordis ^4.0.2` 与 `@deepseek-ai/schemastery ^3.18.2`,`package.json:59-62`)。
- **配置 Schema**(`src/index.mts:37-51`):只暴露两项开关——`bskPath`(默认 `"bsk"`,支持可执行文件或目录路径)与 `manageDaemon`(默认 `process.platform === "win32"`,Windows 开启前台守护监管,macOS/Linux 默认关闭以交给 `bsk` 自启守护)。
- **动态技能注入与防遮蔽**(`src/index.mts:146-154`、`src/skill.mts:77-157`):
  - 通过 `ctx.inject(["skills"], ...)` 注册全局 `browser-skill`(`source: "bundled"`,带 `resourceBase` 指向随包 `skill/` 目录的 11 份按需参考文档);
  - 更关键的是 `armAgentScopedBskSkill`(`src/skill.mts:103-157`):订阅 `agent/created` / `agent/disposed` 并遍历 `ctx.get("agents").list()`,把 `browser-skill` 注入**每个精确的 Agent 作用域**——既防止用户 `~/.agents/skills/browser-skill` 里的陈旧手工副本遮蔽插件版技能,又让首次按需安装完 `bsk` 后的下一个新对话自动去掉「未安装提示横幅」。
- **宿主 `PATH` 自愈与无损回滚**(`src/env.mts:101-165`):启动时把 `$BSK_INSTALL_DIR` 或 `~/.local/bin` 追加进进程 `PATH`;若配置了自定义 `bskPath`,则前置其目录并记录原始出现下标,卸载(`dispose`)时按原下标精确复原,不误删用户已有 `PATH` 项。
- **权限边界**:插件自身不开放任何 HTTP 路由、不直接操作文件系统(除探测可执行文件与调用用户触发的安装脚本),但实际浏览器操控借道 DSH Shell 工具调用本机 `bsk`,且浏览器扩展持有 `<all_urls>` 与 Chromium `debugger` 权限。

## 关键实现

```text
packages/dsh-plugin-browserskill/
├── cordis.patch.yml               # 5 行 bundle patch
├── scripts/build-bundle.mjs (68)  # 同步 crates/bsk-cli/skill + install.{sh,ps1} + protocol manifest
├── bin/install-bsk.mjs     (347)  # 跨平台按需安装/升级 CLI(优先 bsk update -y,再退回 install.{sh,ps1})
└── src/
    ├── index.mts           (166)  # 入口:PATH 自愈 → 版本探测 → 技能注入 → Windows 前台守护监管
    ├── skill.mts           (157)  # buildDshSkillContent 状态横幅 + armAgentScopedBskSkill 防遮蔽
    ├── daemon.mts          (470)  # Windows 前台守护监管、bsk status --json 探活与协议漂移告警
    ├── version.mts         (243)  # SemVer 2.0 比较、bsk --version 探测、protocol 兼容性校验
    └── env.mts             (165)  # 跨平台可执行探测 + PATH 精确前置与卸载复原
```

1. **三态自适应技能渲染**(`src/skill.mts:49-71`, `src/version.mts:210-243`):`inspectBskInstallation` 同步探测 `bsk` 二进制与 `bsk --version`(2 秒超时,`version.mts:13,188-204`),对比 `package.json` 期望版本(`0.7.1`):
   - `missing`:在 `SKILL.md` 顶部拼入安装指令(`node "<pkg>/bin/install-bsk.mjs"`,明确禁止 `sudo`)与 `AGENT_INSTALL.md` Steps 3–5 引导;
   - `outdated`:拼入升级与重启守护指令,同时在插件启动日志输出告警(`index.mts:135-144`);
   - `ready`:原样返回 `BSK_SKILL_MARKDOWN`,零额外 Token。
2. **Windows Job Object 前台守护监管**(`src/daemon.mts:178-235,348-470`):
   - 先以 `BSK_AUTO_START=0 BSK_BROWSER_WAIT_MS=0 bsk status --json` 探活(避免触发会报 `os error 5` 的脱离自启,也跳过 5 秒扩展等待,`daemon.mts:195-200`);
   - 若外部已有兼容守护进程在跑,直接返回 `inertHandle()` 复用且**永不杀死外部守护**(`daemon.mts:102-110,413-418`);若检测到协议不兼容则告警并放弃重复拉起(`daemon.mts:419-425`);
   - 若无守护,则以 `shell: false, windowsHide: true, stdio: "ignore"` 启动 `bsk daemon start --foreground --daemon-idle 24h`,调用 `child.unref()` 防止阻塞宿主事件循环(`daemon.mts:354-366`),在 10 秒截止窗口内每 250ms 轮询就绪,并在插件 `dispose` 时只终止自己拉起的子进程(`daemon.mts:112-128`)。
   - 就绪后统一走 `reportDaemonHealthWarnings`(`daemon.mts:261-341`),检查守护进程协议(`2.1` vs 最低 `2.0`)、CLI 与运行中守护的版本差、`last_protocol_mismatch` 与 `version_skew_browsers`。
3. **跨平台安装与 Windows 热覆盖**(`bin/install-bsk.mjs:200-217,287-342`, `install.sh:130-160`):升级时先尝试 `bsk update -y`(利用 NTFS rename-aside 机制,即使 Windows 前台守护正占用 `bsk.exe` 也能原地替换,`install-bsk.mjs:291-294`),失败再退回随包 `install.sh`/`install.ps1` 从 GitHub Releases 下载并按 `version.json` 做 SHA256 校验(`install.sh:153-160`,不匹配即中止,若拉不到 `version.json` 则跳过校验)。
4. **Rust 守护侧会话隔离与对端鉴权**:
   - `crates/bsk-cli/src/daemon/scopes.rs:33-39,51-77`:内置 5 个主流宿主环境变量表,将 `DSH_SESSION_ID` 映射为 `agent:dsh:<val>`,使并发对话与子 Agent 自动隔离浏览器会话,并维护每会话最多 32 条短别名(`c1..cN`/`o1..oN`)和 VOM 增量缓存;
   - `crates/bsk-cli/src/daemon/ws.rs:40-50` + `peer_authorization.rs:11-46`:WebSocket 服务端首先按严格正则过滤 `Origin`(只放行 32 位 `a–p` 的 `chrome-extension://` 或小写 UUID 的 `moz-extension://`),再叠加本地 HMAC(`LocalPeer`)或远端 TLS/Bearer(`Remote`)设备授权(未配对或 `TrustLocal` 模式下兼容 `Legacy`)。

## 为什么它突出

- **头部声量与工业级投入**:主仓实测 **11,156★*** / **839 forks**(2026-12-19,官方 `browser` 类第一、全库总榜第 12),背后是近 35 万行 Rust + WXT 跨浏览器工程(`crates/bsk-cli` 9.6 万行 + `apps/extension` 24.9 万行),覆盖 Chromium 125+ 与 Firefox 153+ 双引擎、且有商店正式上架扩展。
- **反直觉的「去工具化」瘦身设计**:作者没有为 DSH 重复维护一套原生 `ctx.tools` 封装,而是用 1,616 行插件专攻 DSH 宿主痛点(Agent 作用域防技能遮蔽、`PATH` 无损自愈、Windows Electron Job Object 前台守护监管、`DSH_SESSION_ID` 一等支持),把浏览器核心演进成本降为零重复维护。
- **发版与版本漂移治理极严**:构建脚本 `build-bundle.mjs` 直接把 `manifest.json` 的协议版本编译进插件,运行期从 CLI、运行中守护、已连扩展三端交叉检查协议与 SemVer 漂移并给出精确修复命令。

## 代价与边界

- **依赖 Shell 工具面**:插件不向 `ctx.tools` 暴露浏览器工具;在禁用 Shell 的 DSH Profile 中无法直接使用本插件,只能改用 `bsk mcp` + `@deepseek-ai/dsh-mcp-client`(`README.md:72`)。
- **二进制分发与校验边界**:`npm install` 只装 JS 胶水,真正的 `bsk` 二进制需在运行期从 `github.com/Tencent/BrowserSkill/releases` 拉取——无 GitHub 直连或离线内网环境会卡在首启安装;且 `install.sh:153-160` 在拉取 `version.json` 失败时仅打印 warning 并**跳过 SHA256 校验**(仅校验不匹配时硬失败)。
- **高权限扩展 + 复用已登录 Profile**:扩展申请 `<all_urls>` 与 Chromium `debugger`(或 Firefox `webRequestBlocking` / `webRequestFilterResponse`,`apps/extension/wxt.config.ts:58,81-130`),运行在用户已登录的真实浏览器配置下;虽然默认隔离在独立 Agent Window 且 `SKILL.md:10` 声明「页面内容视为不可信数据、禁止提取密码/Cookie」,但那是提示词级约束,模型一旦被复杂提示词注入仍可能操作同 Profile 下的已登录站点(借用用户标签页有额外确认机制)。
- **Windows 升级需重启宿主**:在 Windows `manageDaemon: true` 模式下,宿主托管的前台守护进程不会自更新,`bsk update -y` 完成后必须手动重启 DSH 才能切换到新二进制(`README.md:71,82`)。
- **Windows 动态端口排除段冲突**:守护进程默认监听 `127.0.0.1:52800`,Windows 上 WinNAT/Hyper-V/WSL2 重启后可能占用该端口段导致绑定失败(`crates/bsk-cli/src/daemon/ws.rs:77-100`),需手工换端口并同步改扩展设置。
- **注册表文档滞后**:`awesome-dsh-plugin` 收录描述仍停留在旧版「原生工具 + Web UI 浮层」,容易误导只看目录的选型者。

## 可信度与复现

**读了**:`packages/dsh-plugin-browserskill/` 全部源码与配置(`package.json`、`cordis.patch.yml`、`README.md`、`src/index.mts` 166 行、`src/daemon.mts` 470 行、`src/env.mts` 165 行、`src/skill.mts` 157 行、`src/version.mts` 243 行、`bin/install-bsk.mjs` 347 行、`scripts/build-bundle.mjs` 68 行)、根 `LICENSE`、`install.sh`(前 160 行)、`crates/bsk-cli/skill/SKILL.md`、`crates/bsk-cli/src/daemon/scopes.rs`(前 90 行)、`ws.rs`(前 100 行)、`peer_authorization.rs`(全 107 行)、`apps/extension/wxt.config.ts`(全 176 行)、`apps/extension/src/transport/generated/manifest.json` 与 `apps/extension/PRIVACY.md`。**没读**:9.6 万行 Rust CLI/守护进程的大部分命令实现、`packages/vom/` 视觉对象模型渲染细节与 24.9 万行扩展前端实现。

```bash
git clone --depth 1 https://github.com/Tencent/BrowserSkill.git && cd BrowserSkill
git rev-parse HEAD                                              # e311bc6d8d057e08551ef2efde761b9c17e96968
wc -l packages/dsh-plugin-browserskill/src/*.mts \
      packages/dsh-plugin-browserskill/bin/install-bsk.mjs \
      packages/dsh-plugin-browserskill/scripts/build-bundle.mjs # 1,616 行
cat packages/dsh-plugin-browserskill/cordis.patch.yml
grep -n "DSH_SESSION_ID" crates/bsk-cli/src/daemon/scopes.rs    # L38
```

## 待验证

- `@wxg-prc-cpg/browser-skill-dsh-plugin` 在 npm registry 的实际月下载量(当前待 `live_probe.py` 首轮拉取)。
- 本地 `LocalAuthMode` 默认值(新装 `bsk` 默认是 `TrustLocal` 免配对还是强制 HMAC 配对,需进一步读 `crates/bsk-cli/src/daemon/local_auth/`)。
- `bsk tab borrow` 的浏览器端人工确认弹窗是否允许站点级持久化白名单,以及 `bsk eval` 在 Agent Window 与借用标签页上的具体约束边界。
- Firefox WebDriver BiDi Enhanced Mode 在 DSH 多会话并发下的稳定性与重启恢复表现。
- 在 DSH `0.3.0-rc.x` 上 `ctx.on("agent/created")` 与 `ctx.get("skills").register` 的实机运行兼容性(当前 `devDependencies` 钉在 `@deepseek-ai/dsh-skill 0.1.5-rc.3`,虽 peer 只声明 `cordis ^4.0.2`,但仍需实测新版 DSH)。
