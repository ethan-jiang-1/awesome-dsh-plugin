# view_ui — 界面与交互

> **状态**:已立册 · **13 张单卡(全部 ★★★)** · `ui` 类 **3,274 条**(占全表 `16,390` 条的 **20.0%**,最大类;0009 新增 **+373** / 删除 **−15** / 改类 **−1**,占比 **+0.2pp**;owners **2,773**,单件 **88%**)· 另跨类纳入 `usage` 类第 1 的观测驾驶舱 `dsh-context` · 数据截止 `edb224dca`(2026-12-19),实时快照 `2026-12-19`(见 [`_data/health.md`](../_data/health.md))。门槛与状态词定义见 [`../AGENTS.md`](../AGENTS.md) §三。

## 读者与价值

- **谁该读**:想把 DSH 对话窗扩展成日常工作台(侧栏、上下文/成本/编队驾驶舱、批注、流式体验、终端 TUI 或垂直桌面发行版)的个人与团队评估者,以及准备在 DSH 壳上做面板或换壳的插件作者。
- **解决什么**:官方 Web 壳开箱可用,但缺多面板工作台、可归因上下文驾驶舱、选区批注、内联可视化、全屏终端与机构/行业桌面整包;自己 fork 改宿主升级即断,而社区 3,274 条条目良莠不齐、不少已被宿主内置能力取代或暗藏越权读盘。
- **适用面**:适合愿意按 DSH 版本线维护插件、能看懂权限与升级耦合的个人与小团队;不适合要求企业级长期二进制 ABI 稳定、零宿主跟升成本或严禁插件绕过 DSH fs 沙箱/读取凭据服务的环境。
- **业务价值**:用 13 张全源码级单卡直接给清“哪条路线值得抄、哪些交互已被宿主收编、每条路线的权限与升级账单在哪”,选型先看「状态」「适用面」「代价」,再看实时星标与月下载。

![view_ui 插件图谱](plugin-map.svg)

> **状态优先**:`at-file` 已被官方 `@file` 取代(`deprecated`),不建议新装,仅作断代与边界参考;其余 **12 张**均活跃可用或作机制样本。平台候选看 `better-sidebar`,上下文/成本/编队驾驶舱看 `dsh-context`,协议路线看 `genui` / `visualize`,换壳看 `dsh-TUI` / `tianshu-tui`,垂直桌面发行版看 `EduWork` / `OmniMux`。
> **怎么读图谱**:顶部置顶头部锚卡,下方按 3 个子分类展开全部 **13 张 ★★★ 源码卡**,标注边车(`⚠ 2026-08-19`)与实时(`2026-12-19`)星标、月下载及扩散候选数;抽样框为**目的性抽样**(锚 + 机制例外),不可直接外推为领域内随机比例。

## 卡表(13 张单卡,全部 ★★★)

| 子分类 | 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 一句话与状态 | 卡 |
|---|---|---:|---:|---|---|
| enhance-shell | `omdsh-dev/DSH-better-sidebar` | 5,526★ / 331,403/mo | 2,216★ / 39,717 | 右栏 Tab 注册表平台候选;0009 扩散 74 候选 | [01](enhance-shell/01-better-sidebar.md) ★★★ |
| enhance-shell | `FSMargoo/dsh-at-file` | 580★ / 15,341/mo | 394★ / — | ⛔ `deprecated`,已被官方 `@file` 取代 | [02](enhance-shell/02-at-file.md) ★★★ |
| enhance-shell | `ZSeven-W/dsh-openpencil` | 273★ / 3,415/mo | 119★ / 2,562 | 外部 Rust 二进制 + loopback iframe 设计画布 | [03](enhance-shell/03-openpencil.md) ★★★ |
| enhance-shell | `omdsh-dev/dsh-annotation` | 175★ / 13,509/mo | 76★ / — | 选区批注纯文本拼稿 + 发完剪 DOM | [04](enhance-shell/04-dsh-annotation.md) ★★★ |
| enhance-shell | `HsiangNianian/dsh-auto-continue` | 225★ / 15,082/mo | 26★ / 3,804 | 宿主单实例续跑状态机:9 判据 / 9 闸门 | [05](enhance-shell/05-auto-continue.md) ★★★ |
| enhance-shell | `Laplace-bit/dsh-smooth-stream` | 109★ / 2,945/mo | 33★ / 937 | 字符揭示时钟 + 合成层跟随弹簧 | [06](enhance-shell/06-smooth-stream.md) ★★★ |
| enhance-shell | `bowenliang123/dsh-context` | 5,659★ / — | 416★ / — | 7 面上下文/成本/Fleet 驾驶舱:双影折叠 + 可审计兼容矩阵;0009 扩散 70 候选(注册表 `usage` 类) | [07](enhance-shell/07-dsh-context.md) ★★★ |
| inline-genui | `omdsh-dev/dsh-genui` | 1,172★ / 60,443/mo | 224★ / — | `dsh-ui` JSON 围栏 + 同源 React;0009 扩散 30 候选 | [01](inline-genui/01-genui.md) ★★★ |
| inline-genui | `Nagi-ovo/dsh-visualize` | 360★ / — | 180★ / — | 工具传整段 HTML + 不透明来源 iframe/CSP | [02](inline-genui/02-dsh-visualize.md) ★★★ |
| replace-shell | `ccch1mneyyy/dsh-TUI` | 9,213★ / 72,412/mo | 2,009★ / 16,959 | 独立进程全屏 TUI + 自有插件 ABI;0009 扩散 9 候选 | [01](replace-shell/01-dsh-tui.md) ★★★ |
| replace-shell | `huiliyi37/dsh-tianshu-tui` | 324★ / 3,090/mo | 217★ / 1,763 | 宿主进程内换壳 + 自研 ANSI live/scrollback 引擎 | [02](replace-shell/02-dsh-tianshu-tui.md) ★★★ |
| replace-shell | `ECNU/EduWork` | 502★(主仓) / none | — | 教育桌面发行版:16 条强制隐私禁用 + OIDC + 15 子包 | [03](replace-shell/03-eduwork.md) ★★★ |
| replace-shell | `omnimux-ai/omnimux-client` | 183★(主仓) / none | — | 本地 AI 视频工作室发行版:47 补丁 + 15 插件 + WebCodecs/DAG | [04](replace-shell/04-omnimux.md) ★★★ |

> **未立卡待孵成员**(人工确认头部例子,详见各子分类 README):`whiteguo233/dsh-openbiliclaw`(enhance-shell)、`vlln/dsh-navbar`(enhance-shell)、`alingalingling/ui-status-label`(enhance-shell)、`pengyue-polaron/deepseek-harness-genui`(inline-genui),以及 0009 新冒头候补 `pointylab/pointy#plugin`(53★ 桌面伴侣)、`Ephemeral-AI-Lab/mayfly#host`(25★ 交互式 TUI)。

## 快照与子分类

本期(Sync 0009,`9dd2d8e54 → edb224dca`)`ui` 达 **3,274 条**(占比 **20.0%**,全表最大类),较上期 `2,917` 净增 **+357**(新增 **+373** / 删除 **−15** / 改类 **−1**,占比漂移 **+0.2pp**);独立 owners **2,773**,单件作者占比 **88%**——仍是供给最分散、新作者进场密度最高的一级类目。

| 子分类 | 定义 | 已立卡 | 成员数(已确认) |
|--------|------|-------:|----------------|
| [enhance-shell](enhance-shell/README.md) | 增强现有壳:侧栏、Tab、观测驾驶舱、批注、续跑、流式手感 | 7 (全 ★★★) | 10 例,平台候选与驾驶舱锚齐备 |
| [replace-shell](replace-shell/README.md) | 换壳与发行版:接管完整界面(TUI)或垂直桌面发行版 | 4 (全 ★★★) | 4 例(2 TUI + 2 发行版) |
| [inline-genui](inline-genui/README.md) | 内联生成式 UI:模型在回复流直接渲染交互组件 | 2 (全 ★★★) | 3 例(双安全路线齐备) |

## 本期动向(Sync 0009)

本期新增 **373 条**(全表第一,占本期全部新增的 20.8%);结合 0009 实时雷达(`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`),形态延续并强化了四条线:

- **观测驾驶舱立卡补齐**:本轮跨类将 `usage` 类第 1 的 `bowenliang123/dsh-context`(5,659★,70 扩散候选,v0.97.0 源码 54.8k 行 + 测试 79.3k 行)纳入 `enhance-shell` ★★★ 单卡,补齐“多面可选接缝 + 投影折叠 + 可审计兼容矩阵”这条重观测型增强壳范式。
- **工作区壳与多会话布局(新增约 243 条含 sidebar/panel/composer/workspace)**:`metal-huang/dsh-workspace-split`(7★,最高 5×6 多会话实时分屏)、`lanlan0811/dsh-lan-canvas`(7★,无限画布原型与就地批注审计)、`DinyDiny/dsh-excalidraw`(5★)把交互面从“单聊输入框”继续推向多会话编排与画布工作台;`better-sidebar` 第三方扩散候选升至 **74**(+4)。
- **屏幕伴侣与新终端壳**:`pointylab/pointy#plugin`(53★,本期 `ui` 雷达星标第一,摇鼠标指哪问哪的跨桌面伴侣)与 `Ephemeral-AI-Lab/mayfly#host`(25★,带表格/Mermaid/旁支会话的新 TUI)继续拓宽“非浏览器壳”的形态。
- **内联可视化与双发行版源码化**:`genui` 扩散候选保持 **30**(本轮新增同名 `liuxing7954/dsh-plugin-genui`);`EduWork` 与 `OmniMux` 均于本轮完成源码级核验升 ★★★,表明“带着钉版运行时发垂直桌面产品”已从概念进入高工程密度阶段。

## 稳定性判读

盘子最大、头部锚清晰(`dsh-TUI` 9,213★、`dsh-context` 5,659★、`better-sidebar` 5,526★ / 331,403 月下载、`dsh-genui` 1,172★ / 60,443 月下载),**`ui` 仍是生态最成熟的赛道**,13 张 ★★★ 源码卡读完后呈现出明显的分层分化:

- **浅层交互被宿主收编**:`at-file` 已被官方 `@file` 取代并因 `ctx.settings.register` 移除而断代;纯“输入框小补丁”的生命周期越来越短。
- **重形态四线并行**:① **右栏平台层**(`better-sidebar` 靠 74 个第三方候选占据右栏注册表位置,但读源码发现其主动取消了 workspace 越界检查);② **重观测驾驶舱层**(`dsh-context` 跨 4 条 DSH 基线挂 7 个可选 UI 面,全部 15 条路由走宿主 `connection.fetch.register` 鉴权,代价是镜像 7 处上游内核公式的“镜子税”与 `credentials.resolve` 余额读取);③ **协议与沙箱层**(`genui` 走 JSON + 同源 React,`visualize` 走整段 HTML + 不透明 iframe/CSP,把工程重心压在协议校验与隔离);④ **换壳与垂直发行版**(`dsh-TUI` 独立进程、`tianshu-tui` 同进程零 IPC、`EduWork` 46 文件 SHA-256 锚点钉版 + 16 条隐私禁用、`OmniMux` 47 补丁定制 0.3.0-alpha.1 + 15 内建插件)。
- **行为与手感下沉为重状态机**:`auto-continue`(15,082 月下载)与 `smooth-stream`(2,945 月下载)说明“续跑可靠性”与“渲染/滚动手感”已具备独立的高频下载面,但难以产生第三方调用链扩散。

判断:`ui` 的竞争重心已从“给聊天窗加块面板”彻底转向**注册表生态位、重观测兼容工程、生成式 UI 安全协议与垂直桌面发行工艺**;选型前必须核对权限边界、外联/凭据访问与宿主 RC 钉版代价。
