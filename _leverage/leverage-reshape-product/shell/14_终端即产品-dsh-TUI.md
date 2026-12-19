---
title: "终端即产品 · dsh-TUI"
domain: reshape-product
kind: sample
positioning: "`ccch1mneyyy/dsh-TUI`：换表层并把首启、降级、更新一起接管的终端产品。"
takeaway: "每档能力一条「退化为 Y」；hold 窗口不被延长；恢复不确定就报错退出。"
read_when: "要换表层做独立应用；或要设计降级链与首启向导。"
status: observed
updated: 2026-12-19
---
# 终端即产品 · dsh-TUI:把 DSH 变成另一个应用

> **状态**:`observed`(机制已核) · **源码同步**:`@deepseek-harness-tui/dsh-tui@0.20.1`（commit `2d6c9a1`，2026-11-17；原复核锚点 `0.17.0` / `83fcf89`） · **读于**:2026-12-19
> **类**:`1` 壳与工作台 · **层**:2 + 3 + 5 + 6 · **★ 9,213 / npm 72,412**（2026-12-19 实时；2026-10-31 快照 `6,381★ / npm 56,569`）
> **一句话**:生态里**唯一一个把"产品"做全了**的插件——同时改 2 层(全新表层)、6 层(自己的首启向导)、5 层(自己的设置文件与默认值)、3 层(启动台/侧栏/时间线),并且已经在把自己**从"插件"改成"应用"**。
> **借鉴价值**:**① "零核心改动 + 卸=无残留"作为可验收承诺;② 能力缺失时"每档一条 `退化为 Y`",最差档也绝不静默;③ 输入解析的 hold 窗口必须是"从首捕获起算、不被后续输入延长",超界**原样重放**;④ 恢复目标不确定时**宁可报错退出**,也不猜一个冷启动;⑤ 更新成功的唯一判据是**进程退出码**。**

> **证据深度**:源码级（README + 上游/仓库接缝）（2026-10-31）
> **样本档案**
> **repo**:[`ccch1mneyyy/dsh-TUI`](https://github.com/ccch1mneyyy/dsh-TUI) · **npm**:`@deepseek-harness-tui/dsh-tui@0.20.1`(全局 CLI 安装);`dsh` 侧走 profile bundle · **peer 面**:40 条 `@deepseek-ai/*` 逐版本枚举（最长列 21 个宿主版本）
> **目录条目**:`data/plugins/ccch1mneyyy__dsh-TUI.yml`(`ui`)
> **装法**:Windows 一键安装器;**或** `npm i -g @deepseek-ai/dsh @deepseek-harness-tui/dsh-tui` 后 `dsh-tui`;**不要用 git URL 装**
> **已在本地挖掘**:`../plugin/_证据/01_壳与工作台-原始挖掘.md` §三（早期 README 摘录）· 源码级核验同步至 `2d6c9a1`（另见 `_digested/view_ui/replace-shell/01-dsh-tui.md`）
> **再深挖去哪**:仓库根**零 `dsh.plugin.json` / `dsh-plugin.json`**（旧稿误记）；唯一 DSH 入口是 `package.json` 的 `dsh.bundle.patch: "./cordis.patch.yml"`（48 行条目 / 499 行）；第三方扩展协议在 `tui-profile/protocols/tui-contributions.js`（`tui.dsh/v1alpha1`）与 `tui-profile/registry/permissions-0.1.json`（8 权限 `GrantStore`）
> **证据链**：固定版本复核见[`02 源码复核`](./_证据/02_dsh-TUI-源码复核.md)（`83fcf89`）及 `2d6c9a1`（`0.20.1`）源码复核同步。

---

## 它想干什么 · 为什么值得借鉴

**意图。** 让 DSH 在终端里长成一个**独立产品**,而不是给 Web 壳挂一行 patch:交付单位是一整套表层——带真输入框的 launchpad、四步首启、自有的 `~/.dsh-tui/settings.json` 与权限文件、自带更新器,以及 `doctor` / `safe` 两条自检命令。作者要解决的麻烦很具体:终端用户得自己拼 profile、自己判断终端支不支持 OSC 777,装坏了还没有入口自检。它明确不做的,是 fork 宿主或新增模型能力——"Zero core changes",只消费公开导出,"install to enable; uninstall leaves no patches behind"。

**意义。** 它补的是第 6 层首启在 Web 上的那块空白:官方只有一个几乎没人用的 `settings.onboarding` 槽,而在 TUI 里"你自己就是应用,接缝随你定"。这也是本 lever 最重要的一次边界示范:换表层不必 fork,前提是把承诺写成可验收的——只写自己的 profile,卸完无残留。它还改了一条惯例:插件默认"缺能力就什么都不做",它要求每一档都给出落点,最差档也不许静默。

**用户价值。** 装之前,用户要先选定 profile 名、pnpm 版本与终端配色,再赌一把剪贴板能不能用;装之后,Windows 一键安装器(per-user、免管理员、全离线、无需预装 Node)或一条 `npm i -g` 就能跑,首启只问四件事,`/setup` 还能重跑。真正觉得值的是两类人:要带非终端同事上手的团队,和在 tmux/SSH 里工作、常遇到"通知不响、图片变问号"的人——现在通知会一路退到**响铃**,而不是消失。代价主要落在作者身上:要维护 52 条降级原文那样的能力矩阵;用户则要接受它不是"零配置",而是"配置被收进产品里",外加 Windows 默认 `danger-full-access` 的安全警告。

**表达（界面与交互）。** 每次普通启动都先落在 launchpad:大字、鲸鱼、快捷动作,外加一个**真输入框**,窄终端则整块丢弃、直接进 chat——"窄了就删"本身就是体验。四步向导的顺序是"能跑起来 → 好看 → 好用 → 记得住"(凭据 / 语言主题 / 模型+工作区 / 快捷键,`?` 随时重看),更新检查放在后台、"永不阻塞首帧",屏先于会话出现。最见功力的是"不显示":宿主缺实验特性时 `/plugin list` 整段消失,身份未验证的面板只标"本次运行的编号"、立即生效但不保存并提示重选,另留了 `DSH_TUI_HOST_ENTRY=0` 与 `DSH_TUI_DISABLE_WIN32_INPUT_MODE=1` 两条回退。

## 0. 一页速览(想抄的人只看这 20 行)

| 问题 | 它的答案 | 支撑 |
|---|---|---|
| 它算插件还是应用 | 正在从"挂载插件"迁到**自己的入口与 composition root**,DSH 以**同进程后端**加载 | `[CAT]` §How It Works |
| 自我约束 | "**Zero core changes**:只消费 DSH 公开导出";"**Install to enable; uninstall leaves no patches behind**" | `[CAT]` |
| 首跑 | **四步向导**:API key / 语言+主题 / 模型+工作区 / 快捷键;`/setup` 可重跑 | `[CAT]` §Quick Start |
| 落地页 | 每次普通启动都落在**带真输入框的 launchpad**(大字 + 鲸鱼 + 快捷动作);窄终端**整块丢弃** | 同上 |
| 首帧预算 | "启动后台检查新版本,**永不阻塞首帧**";"**屏幕先于会话出现**" | `[CAT]` |
| 渲染复杂度 | "长会话按 **O(可见窗口)** 渲染" | `[CAT]` §How It Works |
| 宿主兼容 | **显式白名单 7 条**(`0.2.1-rc.5` … `0.2.0-rc.1`),不匹配分**三档**:硬停+修复指引 / 拒绝+升级指令 / 降级+一次性说明 | `[CAT]` §Quick Start/§Known Limitations |
| Node 闸门 | launcher 检查 manifest 的 Node range;**已知不支持(含 Node 23 与 prerelease)硬停**;range 缺失/无法识别则**放行** + `doctor` 报告"无法判定" | `[CAT]` §Development |
| 恢复失败 | 恢复目标不确定 → **报错退出 1**,绝不静默冷启动、绝不开别的后端的会话、绝不新建会话 | `[CAT]` |
| 输入解析 | 不完整 Win32 记录最多 hold **1 秒**(自首捕获起、**不被后续输入延长**)/ **64 字节**;超界**按到达顺序原样重放为普通按键**——"**可以延迟,绝不丢**" | `[CAT]` §Keybindings & Mouse |
| 退出 | 终端清理后只 drain **渲染器自己的**输入,加 **150ms** 静置窗口 | `[CAT]` |
| 更新安装 | 每 profile 安装器 **30 分钟**墙钟上限;"**输出活动不重置该截止时间**";POSIX 先杀自己进程组、**2 秒**后强杀后代;Windows 用 Job Object 且"installer **挂起状态**下原子入 job" | `[CAT]` §Bounded update installation |
| 更新的成功判据 | "**只有最终进程退出码才算成功;打印出 `Done` 不算**" | 同上 |
| 权限诚实 | "Grants are **behavioural constraints, not a security boundary**";"授予写失败**永不阻塞**安装/启用,只报告" | `[CAT]` §Plugin Ecosystem |
| 装失败显示 | 最多 **6 行脱敏日志**;超过 **16 KiB** 的行省略并提示 | 同上 |
| 最该抄的一句 | "**可以延迟,绝不丢**" | 同上 |

---

## 1. 它在产品里的位置

### 1.1 装配链(一句话给全)

```
dsh profile（独立 dsh-tui profile，与 web-app 零共享 insert 行）→ dsh-base → dsh-TUI cordis.patch.yml（48 行）→ agent preset + DSH services
   → session/event → Channel projection → React components → 自建 react-reconciler + 纯 TS Yoga flexbox 移植 → terminal
```

它**不往 `ctx.slots` 注册**（那是 web Renderer 的槽），而是挂在**同一个 Cordis 装载器与 fiber 生命周期**上（且全仓无 `dsh.plugin.json`，以 `package.json` `dsh.bundle.patch` 为唯一宿主接口）。渲染层**并不依赖 npm `ink` 或 `yoga-layout`**（仅 `keywords` 提及）：源码直接由 `src/ink/reconciler.ts:4-5` 引入 `react-reconciler` + 本地 `dom.ts`（36,721 行）并配 `src/native-ts/yoga-layout/index.ts` 的纯 TS Yoga flexbox 移植（3,303 行 / 100 KB）驱动整棵 UI 树。同时 `resolveTuiHostMode()` 在非 TTY 下分三态：显式 `dsh-tui` 启动则抛错退出，GUI/headless 宿主加载到本行则静默跳过，从而允许与 Web 混装共存。

### 1.2 为什么它是本 lever 最重要的一张反证

| 层的判断 | Web 上的事实 | TUI 上的事实 |
|---|---|---|
| 6 首启 | 官方只有一个 `settings.onboarding` 槽,几乎没人用 | **四步向导 + 落地页 + `/setup` 重跑** |
| 5 默认值 | 由宿主管 | **自有 `~/.dsh-tui/settings.json` 与权限文件** |
| 2 表层 | 只能改槽位与 CSS | **整棵树重画** |

> **结论**:6 层在 Web 里"没有接缝",在 TUI 里"**你自己就是应用,接缝随你定**"。所以"首启层是空的"这个判断**只对 Web 成立**——这是本 lever 必须写清的口径边界。

---

## 2. 机制(可照抄的部分)

### 2.1 零核心改动 + 卸=无残留(可验收)

> "Zero core changes: it consumes only DSH's public exports … **Install to enable; uninstall leaves no patches behind.**"

**为什么这条能验收**:它只往自己的 profile 写(`dsh plugin --profile dsh-tui add …`),不写 `$DSH_HOME/cordis.patch.yml` 这类全局层。对照 `12_厚工作台`:后者必须提醒用户"页面出现两个 sidebar 时删掉老式手动挂载行"——**残留是要用户处理的,那就不是零残留**。

### 2.2 可插拔后端:声明与实现分离 + 懒 import + 授权前置

`tui.dsh/v1alpha1`（`tui-profile/protocols/tui-contributions.js:3`）与 `ctx.tuiPluginHost`（`src/dsh-adapter/plugin-host.ts:1-40`）将 dsh-TUI 自身做成二级插件宿主，包含 8 权限 `GrantStore`（`tui-profile/registry/permissions-0.1.json`：`storage.local.read/write`、`messages.observe.read`、`commands.invoke` 及 4 条默认 deny 的 `session.*.intercept`）与准入册 `tui-profile/registry/registry-0.15.json`。其可插拔 `Backend` contribution 遵循五条约束：

1. 启动时**扫描 profile 声明的 bundle**（不依赖 `dsh.plugin.json`——本仓自身零 `dsh.plugin.json`）；
2. 按包清单与 `tui.dsh/v1alpha1` contribution 协议完成准入注册（conformance 由 `tui-profile/scripts/conformance.mjs` 校验）；
3. 实现从包的 **`backend` export** 读,且**只在真的选中该 backend 时才 import 那个模块**;
4. 每个 bundle **最多一个** backend,handler id 必须与声明一致;
5. **等待授权的条目不探测也不加载**,即使启动时被点名请求。

> 这是"可插拔后端"的模板:**声明(数据)与实现(模块)分离、懒 import、授权在探测之前**。第 5 条最容易漏——很多系统"先探测再问",等于把未授权模块也拉进了内存。

**插件子组件的准入规则**(可直接抄成校验器):导出的子组件按其 **ESM entry 最近的 package manifest** 做准入,**包括 import-only 与条件导出**;它们**不继承外层包的 identity**。含义:monorepo 里 re-export 别人的组件不会被误判成你的包。

### 2.3 输入解析:hold 窗口的三条铁律

| 铁律 | 值 |
|---|---|
| 起点 | **从首捕获起算** |
| 延长 | **不被后续输入延长**(否则高频输入会让 hold 永不结束) |
| 上限 | **1 秒 / 64 字节**,超界 → **按到达顺序原样重放为普通按键** |
| 承诺 | "literal input can be delayed, but is **never dropped**" |
| 认领条件 | "证据受限":"**没有查询在等回复就不认领任何东西**",所以 `Esc` 后立刻打 `[?61;4c` 仍照常进 prompt |

同一个 1 秒 / 64 字节出现在三处:不完整 Win32 输入记录、终端响应(DA1/DA2/DSR/DECRPM/XTVERSION)、SGR 鼠标报告。

> **抄这条**:凡"要等后续字节才能判定"的解析器(模糊输入、粘包、代理协议),**必须有一个从起始时刻算起的硬窗口 + 字节上限**,并且超界时**原样放行**。否则一次半截输入能让输入框卡死。

### 2.4 能力缺失:每档一条"退化为 Y"

| 能力 | 退化链 |
|---|---|
| 通知 | OSC 777(Ghostty/WezTerm,**分 title/body**)→ OSC 99(Kitty)→ OSC 9(iTerm2/Warp,**标题前缀**)→ **响铃** |
| 通知兜底 | Windows 写不进 `AppUserModelID` → **回落响铃,不允许静默** |
| 通知让位 | 运行 profile 里有**启用中**的第三方通知插件 → **让位**(不 toast 不铃);**装了但禁用则不抑制** |
| 通知不该发 | "**重放、取消、失败不通知**" |
| 图片 | 能力缺失 → **文本回落** |
| 剪贴板 | PowerShell 两条路径(各 **2 秒**超时)→ **OSC 52**(需终端支持);"**SSH 永不写远端原生剪贴板**" |
| 面板 | "窄终端与 inline 模式保留**全屏**面板"(侧栏重排不了就整屏) |
| 浮层 | "`/btw` 在其侧栏渲染不出来时用**浮层**" |
| sixel 自愈 | 允许 **1 个挂起回复(500ms)**;无应答或 **10 秒内 3 次修复** → **暂停 60 秒** |
| 颜色 | monochrome / 16 / 256 / truecolor 四档;`NO_COLOR` / `FORCE_COLOR` 沿用既有策略 |
| 终端标记 | 私有模式只在**真的进了**才启用重组;"一台机器**可能**跑该模式" ≠ 已进入 |

> 抄这条的判断顺序:**先列能力,再列每一档的落点,最后检查最差档是否"不静默"**。响铃、纯文本、不激活——三种都算合格落点;"什么都不显示"不合格。

### 2.5 恢复:宁可报错,也不猜

| 情形 | 行为 |
|---|---|
| 恢复目标不确定(记下的 backend 已不存在) | **报错退出 1**;"never a silent cold start, never another backend's session, never a new session" |
| 唯一例外 | safe mode 的 "retry normal startup" 若 backend 没了 → **降级为一条 warning + 冷启动** |
| 宿主缺某实验特性 | `/plugin list` **整段不显示**;`/team` 只在团队服务挂载后出现在 Help 与 `/` 补全 |
| 身份未验证的面板 | **临时**:设置里显示"本次运行的编号",开关**立即生效但不保存**;`actN:panel` 旧条目**无法安全映射** → 提示移除并重选 |

> 最后一条是本卡最罕见的诚实设计:**承认"我这次没法把你的选择存下来"**,而不是存一个会错位的 id。

### 2.6 更新与预算:数字要能当合同

| 项 | 值 |
|---|---|
| 安装器墙钟上限 | **30 分钟**(`DSH_TUI_UPDATE_TIMEOUT_MS` 改);**输出活动不重置该截止时间** |
| 取消 | POSIX 先杀自己的进程组,**2 秒**后强杀剩余后代;Windows 用 Job Object,"installer 在**挂起状态**下原子入 job" |
| 成功判据 | "**只有最终进程退出码才算成功**;打印 `Done` 不算" |
| 失败后果 | 超时/取消/未确认清理 → 非零退出,并**阻止重试、陈旧文件移除、修复与 TUI 替换** |
| 退出 | 终端清理后只 drain 渲染器自己的输入 + **150ms** 静置 |
| 堆取证 | `DSH_TUI_HEAP_WATCH=1` 才开;**每 15 秒**采样;阈值 **1024/1536/2048/2560/3072 MiB** 各一张快照;保留**最多 4 个 64 KiB 日志 + 2 张快照、合计 ≤1024 MiB** |
| 通知正文 | 单行纯文本、**≤200 字符**(剥 Markdown);OSC 777/9 额外 **2048 字节**序列预算 |
| 插件命令结果块 | 每块 **≤200 行 / 65,536 UTF-16 单元 / 每行 4,000 cell**,超出加**可见截断标记**;旧块在**共享 600 行**预算内驱逐 |
| TPS | 含隐藏推理时间、**不含工具执行时间**;**≤500ms 的解码段不计入 TPS 样本**(token/成本仍计全) |

### 2.7 版本:白名单 + 三档行为

| 档 | 触发 | 行为 |
|---|---|---|
| **硬停 + 修复指引** | DSH 0.1.7 上 `/settings` 需 `@deepseek-ai/schemastery 3.18.3+` | "宁可起不来,也不给一个不能编辑的设置页" |
| **拒绝 + 升级指令** | DSH `< 0.1.2-alpha.3` | 拒绝 `/model` 热切换(这些版本的子代理会继承原路由) |
| **降级 + 一次性说明** | safe mode 记录的 backend 不存在 | warning + 冷启动 |

配套:主兼容目标写在最显眼处;**两条"不要用 git 装"的实测结论**(源码 manifest 留 workspace 依赖、`vendor/dsh-std` 是 submodule、pnpm ≥11 拒绝 git-hosted `prepare`);**"没测什么"写进 README**:如 Codex 0.160.1 后端"通过九项无凭据离线检查与八项 daemon 恢复检查,无模型回合、无计费;**真实订阅登录、带凭据的模型调用与真实 TTY 交互未运行**"。

---

## 3. 体验

### 3.1 首次使用逐屏

| 屏 | 内容 |
|---|---|
| 0 · 安装 | Windows 一键安装器(**per-user、免管理员、全离线、无需预装 Node 或 DSH**);或 `npm i -g @deepseek-ai/dsh @deepseek-harness-tui/dsh-tui` 后 `dsh-tui`(首跑自动初始化 profile,需 pnpm) |
| 1 · 落地页 | 带**真输入框**的 launchpad(大字 + 鲸鱼 + 快捷动作);短/窄终端**整块丢弃**;`/settings` 可关掉直达 chat |
| 2 · 向导① | **API key**(DeepSeek 官方路线要 `DEEPSEEK_API_KEY`;0.2.0-rc.1+ 也可之后 `/auth login deepseek-account`) |
| 3 · 向导② | **语言 + 主题** |
| 4 · 向导③ | **模型 + 工作区** |
| 5 · 向导④ | **快捷键速览**(`?` 随时重看) |
| 6 · 首屏 | 三种开场 intro、点击唤醒、"**第一个任务后冻结**";实时工作状态、流式 thinking、context 进度条、TPS 表 |

### 3.2 随时可跑的自检(本卡最值得抄的产品动作)

| 命令 | 用途 |
|---|---|
| `dsh-tui doctor` | 起飞前环境检查;**报告"兼容性无法判定"这类不确定项** |
| `dsh-tui safe` | 只读诊断 + 插件清单 + 修复指引 |
| `dsh-tui safe --rescue` | **构建零 lib 依赖的干净救援 profile `dsh-tui-safe`**（`bin/dsh-tui.js:108`，profile 损坏时仍可运行） |
| `dsh-tui version` / `help` | "**即使没装 `dsh` 也能用**" |

### 3.3 权限与边界:把"我不是安全边界"写出来

- "**Grants are behavioural constraints, not a security boundary.**"
- "授权**按 component id 记**,所以留下的条目会让任何后来复用该 id 的包**静默继承**它们。"
- "授予写失败**永不阻塞**安装/启用,只报告。"
- **`enable` 永不被 gate 2 拒绝**——"它是修复动作"。
- Windows profile **默认 `danger-full-access` + approval `never`**,README 顶部给了安全警告;且"**不自带沙箱**,用当前 profile 的 fs/shell/sandbox/approval 策略"。

### 3.4 模型看到的

**按角色裁剪 + 声明式抢占**:

| 机制 | 行为 |
|---|---|
| Agent Teams 工具替换 | 请求里带 `spawn_teammate` → **丢掉 `subagent` / `subagent_fork`**,团队的 `send_message` / `list_agents` / `interrupt_agent` / `wait_agent` 顶替同名旧控件;团队关闭时旧工具回来;非团队成员的子代理(workflow、ralph)**保留 `subagent` |
| 隐藏不适用工具 | 从 kernel Minimal 与 liangshen preset **隐藏 `create_worktree`**(它们的常驻 shell 会留在原目录)与 session-search 的五个工具 |
| retry 策略 | 在 `llm-pi-ai` 设置段**种** 5 次尝试 + 识别 `STREAM_CLOSED`;"**只给没有显式 `retryPolicy` 的路由种,休眠通道永不写**" |

---

## 4. 证据与边界

| 口径 | 值 |
|---|---|
| ★ / npm | **9,213★ / npm 72,412**（2026-12-19 实时；2026-10-31 快照 `6,381★ / npm 56,569`） |
| 源码锚点与回归门 | `2d6c9a1`（`@deepseek-harness-tui/dsh-tui@0.20.1`，251,109 行 TS/TSX）；40 条 `@deepseek-ai/*` peer 逐版本枚举（最长 21 版）、137 个 `verify:*` 关卡、`host-replica.snapshot.json` + `patch-surface.snapshot.json`（与 web-app 零共享 insert 行 `insertsSharedWithWebApp: []`） |
| 渲染与协议事实 | 无 npm `ink`/`yoga-layout` 依赖，用自建 `react-reconciler` + 纯 TS Yoga 移植；全仓无 `dsh.plugin.json`；自有 `tui.dsh/v1alpha1` + 8 权限 `GrantStore`；Sync 0009 扩散候选 9 条（仅 2 条真对接，且 `dsh-speed` 仍需 patched dsh-TUI） |
| 构建/运行 | CI 用 Node 24 + pnpm 11;包支持 Node `^22.19 || >=24` |
| **已知偏差** | ① "SSH 永不写远端原生剪贴板";② SIGKILL / native abort / 事件循环完全阻塞**无法保证**进程内清理,恢复交给终端或外部监管;③ `/thinking` **不持久化**;④ "只有初始化的会话不落盘,重启即全新";⑤ **git URL 安装不支持** |


---

## 5. 可迁移洞察

| 触发问题 | 可迁移洞察 | 机制依据 | 为什么有效 / 代价 | 移植时改什么 | 成立边界 | 抄错后果 |
|---|---|---|---|---|---|---|
| 想改壳但不想 fork | 只消费公开导出，并把“卸载=无残留”写成可验收承诺（只写自己的 profile）。 | `[SRC-TARGET]` 公开 API/包根 import；不写 `$DSH_HOME/cordis.patch.yml`。 | 可跟随上游；代价是受公开面限制。 | 列出依赖的公开符号与版本闸门。 | 公开面变更即需适配。 | 写全局层 → 卸载留残留。 |
| 可插拔后端 | 包根声明文件 + `backend` export + 选中才 import + 每包一个后端 + 未授权不探测。 | `[SRC-TARGET]` 后端发现与延迟加载。 | 启动快、授权清晰；代价是发现/选择逻辑复杂。 | 定义声明 schema、选择 UI 与授权门。 | 启动即 import 全部会爆炸。 | 全量 import → 内存/授权双爆。 |
| 首启 | 四步向导（凭据/外观/模型+工作区/快捷键）+ 可重跑命令 + 落地页真输入框。 | `[SRC-TARGET]` 向导命令与步骤。 | 顺序“能跑→好看→好用→记得住”；代价是步骤多。 | 按自家依赖重排步骤。 | 先问高级设置会流失。 | 落地页无输入框 → 用户不知从哪开始。 |
| 启动查更新 | 后台检查、永不阻塞首帧；屏幕先于会话出现。 | `[SRC-TARGET]` 异步 updater。 | 弱网不黑屏；代价是更新提示晚到。 | 定义检查时机与非阻塞渲染。 | 同步检查会卡首帧。 | 同步查更新 → 黑屏十几秒。 |
| 输入解析需要等待字节 | hold 窗口从起始算、不被后续延长；字节上限；超界原样放行。 | `[SRC-TARGET]` 起始计时 + 上限 + passthrough。 | 高频输入可结束；代价是复杂转义需放行策略。 | 按协议定 1s/64B 等阈值。 | 以“最后一次输入”计时会永不结束。 | 超界丢弃 → 吞键。 |
| 能力缺失/版本不兼容 | 每档一条“退化为 Y”，最差档必须不静默；版本分三档（硬停/拒绝+升级/降级+说明）。 | `[SRC-TARGET]` 能力矩阵与三档闸门。 | 用户知道发生什么；代价是分支多。 | 列能力矩阵与闸门判定。 | launcher 闸门对缺失/未知 range 放行并 doctor 报告。 | 一律硬停或一律降级 → 起不来或白屏。 |
| 更新安装 | 墙钟上限且输出活动不重置；杀自己进程组；宽限期；Job Object 原子入。 | `[SRC-TARGET]` updater 超时/进程树/原子替换。 | 防卡死与半更新；代价是平台差异。 | 定义超时、进程组、原子替换与失败回滚。 | 成功判据只看退出码，不信日志。 | 用输出活动当心跳 → 卡住永不超时。 |
| 通知/权限/大输出 | 有同类插件启用则让位；权限明说“不是安全边界”；大列表分页+预算+显式截断。 | `[SRC-TARGET]` 通知让位、权限写入不阻塞、扫描预算。 | 避免打扰与卡顿；代价是功能受限。 | 定义让位条件、权限语义与截断提示。 | 装了但禁用不抑制。 | 两插件同时弹，或静默截断。 |
| “我没测什么” | 把已验证/未运行写进 README/卡片。 | `[DOC]` 兼容与测试说明。 | 保护可信度；代价是要持续维护。 | 每次发布更新验证矩阵。 | 只写“已支持”会被一次失败击穿。 | 过度承诺 → 一次真实失败毁掉全部可信度。 |
## 6. 失效条件与降级

| 触发 | 行为 |
|---|---|
| 终端不支持某协议 | `OSC 7501` 等**被忽略**(序列无害);通知降到响铃 |
| Windows 写不进 `AppUserModelID` | **回落响铃**,不静默 |
| tmux 未开 passthrough | OSC 通知需 `set -g allow-passthrough on`;focus 需 `set -g focus-events on` |
| 嵌入宿主不兼容私有模式 | `DSH_TUI_DISABLE_WIN32_INPUT_MODE=1` |
| 终端从不进入该模式(mintty/GitBash) | 保留经典 VT 路径:单独 `Esc` 不延迟,超时后字母**不被吞** |
| 不可捕获退出 | 无法保证清理,交给终端或外部监管 |
| 新启动路径出问题 | `DSH_TUI_HOST_ENTRY=0` 回到旧路径 |
| sixel 光标错位 | 自愈;无应答或 10 秒内 3 次 → 暂停 60 秒;`DSH_TUI_SIXEL_CURSOR_HEAL=0` 关 |
| 宿主没带实验特性 | 相关命令/段落**整段不显示** |
| 授予写失败 | **不阻塞**,只报告 |
| 取消装插件太晚 | "**等它装完**",不假装取消成功 |
| workspace 失去注册 | 降级为 "**History only**"(仍可读,不可改名/移除) |
| 库迁移 | 用官方 `node:sqlite.backup()`,**先探测能力再只读打开源库**,含已提交 WAL 得一致快照,"**绝不手工拷活库/WAL 对**" |

---

## 7. 开放问题

- [ ] `[OPEN]` 它在从"插件"变"应用"。**这条路的终点是不是"DSH 变成它的后端"**?那时"DSH 插件生态"与"终端应用生态"是同一个生态吗?
- [ ] `[OPEN]` 它的白名单有 7 条宿主线,且明确"主兼容目标是 rc.5"。**逐条验证 + 白名单**与 `31_驾驶舱`/`81_协作` 的"只声明下界 + 矩阵文档"是两种策略,哪个更适合"改壳"?
- [ ] `[OPEN]` "授予按 component id 记,后来的包会**静默继承**"已写明。**有没有更好的键**(内容哈希?签名?)能避免继承?
- [ ] `[OPEN]` 它把 `/thinking` 定为不持久化、把"只有初始化的会话"定为不落盘。**"哪些状态该活过重启"有没有可复用的判断标准**?
- [ ] `[OPEN]` 它有 `doctor` / `safe` / `safe --rescue` 三条自检命令。**Web 侧为什么没有对应物**?(是不是因为 Web 的"坏"表现为"页面打不开",无处运行 doctor?)
- [ ] `[OPEN]` 它把 30+ 条降级都写成"退化为 Y"。**这套矩阵能不能抽成行业通用的"能力-降级表"格式**?
