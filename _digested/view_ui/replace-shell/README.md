# replace-shell — 换壳与发行版

> 替换 DSH 的完整界面:把 web UI 换成终端全屏 TUI 或其他形态;或以 DSH 为运行时发行垂直桌面产品。

## 定义

两类成员:① 插件接管整个呈现层,DSH 变成另一个界面(TUI);② 以 DSH 为运行时的**垂直发行版**——自带桌面壳、预装插件组合与机构/行业接入,卸载后整套体验消失。判定标准:卸载后界面消失,不是"少一块"而是"换一套"。

## 成员(人工确认)

| 条目 | 星标 ⚠ | 说明 |
|------|--------|------|
| ccch1mneyyy/dsh-TUI | 2009 | Claude Code 风格全屏终端 UI([01-dsh-tui](01-dsh-tui.md) ★★★) |
| huiliyi37/dsh-tianshu-tui | 217 | **宿主进程内换壳**:ANSI 引擎接管终端,自己管 live 区/scrollback、零 IPC([02-dsh-tianshu-tui](02-dsh-tianshu-tui.md) ★★★) |
| ECNU/EduWork | 476(主仓,2026-12-05 实测) | **教育发行版**:桌面运行环境 + 12 子包随包插件 + OIDC 机构接入 + 公版隐私加固;release v0.4.15(12-02)近按日发版([03-eduwork](03-eduwork.md) ★★,未读源码) |
| omnimux-ai/omnimux-client | 175(主仓,2026-12-05 实测) | **电商视频发行版**:本地 AI 视频工作室,3 子包(clip/market/workflow)上架注册表;AGPL/商业双许可;v2.0.29(12-05)([04-omnimux](04-omnimux.md) ★★,未读源码) |

**成员横向对照**:dsh-TUI 下载/星 ≈ 8.4(16959/2009),tianshu-tui ≈ 8.1(1763/217)——两条都"装机相对围观偏低",量级几乎一样。发行版两例的量纲属主仓,与 TUI 不可直接比。

## 立卡条件

≥1000 星,或成为某类用户的事实入口。

> 本轮破例:tianshu-tui 217 星未达 1000;按"第二套实现 + 另一条换壳架构(进程内 vs 独立进程)"立卡。门槛未变。
> 0008 破例:EduWork 476★ / omnimux 175★ 未达 1000;按"发行版新形态首例 + 型号多(12/3 子包)+ 版本机活跃(v0.4.15 / v2.0.29 按日发版)"立 ★★(未读源码,证据级如实降档)。门槛未变。

## 生长

换壳是一条**独立路线**,与 enhance-shell 不可比:换壳的代价是接管全部渲染与交互(更新跟随宿主 API 断裂),收益是完全控制体验。两条路线的优劣判断要分开写,不要混在一张表里排名。

**换壳内部已分三条实现路线**:

- **dsh-TUI**:自己起进程、自己组 profile;依赖宿主的**装载语义**(profile / bundle patch / 行 id / loader 行为 / `session/event`)。
- **tianshu-tui**:宿主进程内的 profile bundle,拿到的是同一个 Cordis `Context`;没有 IPC、没有重连,复用宿主 session/agent,自己写 ANSI 引擎接管终端——**live 区增量重绘 + 行级 diff + CPR 自愈 + 稳定前缀 append 进 scrollback**。代价换成进程内耦合:宿主 API 一断,界面直接起不来。
- **EduWork / OmniMux(发行版,0008 新增)**:自带桌面壳 + 钉版 DSH 运行时 + 预装插件组合,垂直场景(教育 / 电商视频)整包分发;注册表只收其插件子包,发行版本体在注册表外。代价是**整包钉版**(EduWork 钉 0.2.2-rc.3)+ 发行工艺自担(隐私加固/机构接入/双平台打包)。

前两者是"换呈现层",第三者是"带着运行时发垂直产品";失效面依次是:宿主装载语义、进程内 API、上游版本线。

## 路线对照(换壳 vs 增强壳)

| | 增强现有壳([enhance-shell](../enhance-shell/README.md)) | 换壳(dsh-TUI) |
|---|---|---|
| 做法 | web UI 里加侧栏 / Tab | 自己起进程、自己组 profile |
| 依赖宿主的什么 | 一个注册点(Tab API) | **装载语义**:profile / bundle patch / 行 id / loader 行为 / `session/event` |
| 失效时的表现 | 少一块面板 | 整个界面起不来 |
| 兼容成本 | 跟随 web 客户端 API | 跟随 ~40 个官方包的版本线(peerDependencies 逐版本枚举) |
