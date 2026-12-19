# replace-shell — 换壳与发行版

> 替换 DSH 的完整界面:把 Web UI 换成终端全屏 TUI 或其他形态;或以 DSH 为运行时发行垂直桌面产品。

## 定义

两类成员:① 插件接管整个呈现层,DSH 变成另一个界面(TUI);② 以 DSH 为运行时的**垂直发行版**——自带桌面壳、预装插件组合与机构/行业接入,卸载后整套体验消失。判定标准:卸载后界面消失,不是“少一块”而是“换一套”。

## 成员(人工确认,全部 ★★★ 源码级)

| 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 说明 |
|------|---:|---:|------|
| ccch1mneyyy/dsh-TUI | 9,213★ / 72,412/mo | 2,009★ / 16,959 | **独立进程换壳**:Claude Code 风格全屏 TUI + 自建 Ink/Yoga 渲染栈 + 自有插件 ABI;0009 `delta.py` ③b **9 个第三方候选**(5 同名 + 4 描述,其中 3 条适配终端面)([01-dsh-tui](01-dsh-tui.md) ★★★) |
| huiliyi37/dsh-tianshu-tui | 324★ / 3,090/mo | 217★ / 1,763 | **宿主进程内换壳**:ANSI 引擎接管终端,自管 live 区/scrollback、零 IPC(GitHub 现跳转 `Primordial-Order/dsh-tianshu-tui`)([02-dsh-tianshu-tui](02-dsh-tianshu-tui.md) ★★★) |
| ECNU/EduWork | 502★(主仓) / none | — | **教育垂直发行版**:46 文件 SHA-256 锁定 DSH `0.2.2-rc.3` + 16 条强制隐私禁用 + OIDC 机构网关 + Noise_IK 加密中继 + 15 子包(入册 12);`v0.4.15`([03-eduwork](03-eduwork.md) ★★★) |
| omnimux-ai/omnimux-client | 183★(主仓) / none | — | **电商视频垂直发行版**:47 补丁定制 DSH `0.3.0-alpha.1` + 15 内建插件(入册 3:clip/market/workflow)+ WebCodecs/FFmpeg 混合导出 + 纯文件 DAG 引擎;`v2.0.36`([04-omnimux](04-omnimux.md) ★★★) |

> **量纲提示**:`dsh-TUI` 与 `tianshu-tui` 均为独立 npm 插件包(2026-12-19 实时下载分别为 72,412/mo 与 3,090/mo);`EduWork` 与 `OmniMux` 走桌面安装包分发(`npm: none`),星标量纲归属发行版主仓而非单个注册表子包,四者星标不可混作同一量纲直接排名。

## 立卡条件

≥1,000 星,或成为某类用户的事实入口。

> 历史破例:`tianshu-tui`(⚠ 217★ / 实时 324★)按“第二套换壳架构(进程内零 IPC vs 独立进程)”立卡;`EduWork`(502★)与 `OmniMux`(183★)按“垂直桌面发行版新形态 + 多子包批量投放(12/3 入册,仓内各 15 包)”破例立卡,并于 Sync 0009 全部完成源码审计升至 ★★★。默认门槛未变。

## 生长

换壳是一条**独立路线**,与 `enhance-shell` 不可比:换壳的代价是接管全部渲染与交互(宿主一升级即整壳断裂),收益是完全控制体验。两条路线的优劣判断要分开写,不混在同一张表里排名。

**换壳内部已分化出三条源码验证的实现路线**:

- **独立进程换壳(`dsh-TUI`)**:自己起进程、自举 `dsh-tui` profile、用自研 React reconciler + 纯 TS Yoga 接管全屏终端;依赖宿主的**装载语义**(profile / bundle patch / 行 id / loader / `session/event`),并用 137 个 `verify:*` 关卡与 21 个宿主版本快照对抗漂移。
- **宿主进程内换壳(`tianshu-tui`)**:标准 profile bundle,直接拿宿主同一 Cordis `Context`;没有 IPC、没有重连,自写 ANSI 引擎分出“底部增量 live 区 + 只追加 scrollback + CPR 光标自愈”。代价换成**精确 RC 进程内耦合**(16 个 peer 精确钉单个 RC,宿主升级启动即 hard fail)。
- **垂直桌面发行版(`EduWork` / `OmniMux`)**:把 DSH 当底层运行时包进桌面安装包,叠加定制壳、隐私策略与整组垂直插件;注册表只收其暴露出来的子包接口面,发行版本体在注册表之外。失效面是**整包上游版本线**与补丁/哈希锁定债。

前两者是“换呈现层”,第三者是“带着运行时发垂直产品”;失效面依次是:宿主装载语义、进程内 API、上游版本线。

## 路线对照(换壳 vs 增强壳)

| 维度 | 增强现有壳([enhance-shell](../enhance-shell/README.md) · `better-sidebar`) | 换壳(`dsh-TUI`) |
|---|---|---|
| 做法 | Web UI 里挂侧栏 / Tab 注册表 | 自己起进程、自己组 profile、自建渲染栈 |
| 依赖宿主的什么 | 有限注册点(Tab / Slot API) | **装载语义**:profile / bundle patch / 行 id / loader 行为 / `session/event` / `Agent.followup` |
| 失效时的表现 | 少一块面板,主对话仍可用 | 整个界面起不来(需 `doctor` / `safe` 救援 profile) |
| 兼容成本 | 跟随 Web 客户端 API | 跟随 ~40 个官方包的版本线(`peerDependencies` 逐版本枚举,配 137 个回归关卡) |
| 扩散形态(0009 基线) | 74 个第三方候选(1 同名 fork + 73 描述) | 9 个第三方候选(5 同名 + 4 描述,其中 3 条面向终端面) |

## 发行版对照(`EduWork` vs `OmniMux`)

| 维度 | [EduWork](03-eduwork.md) | [OmniMux](04-omnimux.md) |
|---|---|---|
| 垂直场景与主体 | 高校教学与科研工作台(华东师范大学 org) | 电商/UGC 本地 AI 视频工作室(商业公司产品) |
| 上游 DSH 定制工艺 | 精确钉 `0.2.2-rc.3@38a6a5c9`,SHA-256 锁 46 个上游文件做构建期锚点替换 | 钉 `0.3.0-alpha.1@741a7ae1`(submodule),叠加 `app/patches/` **47 个 `.patch` 文件** |
| 许可模型 | 根仓 **MulanPSL-2.0**(子包多为 MulanPSL-2.0 / MIT) | 根仓与 `clip`/`workflow` 为 **AGPL-3.0 / Commercial 双许可**(仅 `app` 与 `market` 为 MIT) |
| 隐私与外联边界 | 双层硬禁用 16 条遥测/官方账号/反馈 + 源码剥离账号发布器 + OIDC 令牌隔离在 Host | 关桌面遥测与 `session-log-deepseek` 默认值;但打包版每 6h 探测 `dl.omnimux.ai`、`omnimux` 默认远程拉 `/api/pricing`,上游会话遥测保留 `FEEDBACK_ONLY` |
| 随包规模 vs 注册表 | 仓内 15 子包 + 28 内建插件(注册表收 **12** 子包跨 9 类) | 仓内 15 本地插件(注册表收 **3** 子包:`clip`/`market`/`workflow`) |
| 核心基础设施亮点 | `dsh-oidc` PKCE/JWKS + `dsh-remote-access` Noise_IK E2EE + `audit-eduwork-distribution` 公版/机构审计 | `omnimux-clip` WebCodecs+FFmpeg 混合导出 + `omnimux-workflow` 纯文件 DAG 断点恢复 + `omnimux-market` 多源市场与 SHA 钉死安装 |
