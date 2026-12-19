---
title: "BACKLOG · 候选池（分诊结果与缺口）"
domain: lifecycle
kind: index
positioning: "42 个过影响力门的 bundle 分诊结果：16 项原排期已闭环（15 已成卡、1 关单暂缓）、12 备选、8 降级、8 被拒；附 Releases 载体缺口。"
read_when: "要补样本、或想知道某个包为什么没进卡。"
status: living
updated: 2026-12-19
budget: 115
---
# 候选池

> 分诊口径见 [`RESEARCH`](./RESEARCH.md) §1。**过影响力门 ≠ 入选**；第二道门是"载体事实来自包清单或源码"。
> 首批分诊日期 **2026-11-01**（npm 近 30 天 + GitHub API 实时）；**2026-12-19（Sync 0009 / `edb224dca` / 16,390 条）复审闭环悬空排期并更新缺口**。

## 1. 原排期（16 项，已全部闭环：15 已成卡 / 1 关单暂缓）

| 批 | 包 | 阶段 | 载体 | 机制主题 | 状态 |
|---|---|---|---|---|---|
| 1 | `@wenaixi/cfbridge` | 装 | own-cli | 装后自证 | 已成卡 |
| 1 | `dsh-origin-plugin` | 装 | host-row + `!!js` | 通道与坑 | 已成卡 |
| 1 | `dsh-rhine-splash` | 起 | index-inject | 首启引导与可推迟 | 已成卡 |
| 1 | `dsh-update-checker` | 起 | web-route | 生效边界 | 已成卡 |
| 2 | `dsh-isolation-gate` | 配 | host-row | 默认值与分层 | 已成卡 |
| 2 | `dsh-free-search` | 配 | host-row | 默认值与分层 | 已成卡 |
| 2 | `dsh-tool-guardian` | 首启 | command | 首启引导与可推迟 | 已成卡 |
| 2 | `dsh-skill-cockpit` | 首启 | own-cli | 装后自证 | 已成卡 |
| 3 | `dsh-free-models-hub` | 装 | host-row | 通道与坑 | 已成卡 |
| 3 | `@zseven-w/dsh-noema` | 起 | host-row | 生效边界 | 已成卡 |
| 3 | `dsh-doctor` | 起 | own-cli | 自愈与回滚 | 已成卡 |
| 3 | `@benz-ai-x/dsh-24pa` | 首启 | boot-hook | 工作区·会话预置 | 已成卡 |
| 4 | `sage-mem` | 首启 | client-slot | 首启引导与可推迟 | **已关闭/暂缓（不单独成卡）** — 2026-12-19 复审：npm `sage-mem@2.1.22`（`gezi-wen/sage-mem`）主价值为本地 Markdown 跨会话记忆，无独特首启载体机制；`client-slot` 已在 6 张卡里作兼看覆盖，首启已有 3 张卡（`41`/`42`/`43`），不另占卡位 |
| 4 | `dsh-tinyfish` | 装 | host-row | 通道与坑 | 已成卡（改判为装） |
| 4 | `@dfy-plugins/dsh-bundle` | 配 | host-row | 迁移与导入 | 已成卡 |
| 补 | `dsh-context-guardian` | 起 | own-cli + command | 生效边界 | 已成卡 |

## 2. 备选（12 个，分诊为 candidate）

分诊给了 `candidate` 但没排期的，**任一主选核完不成立就顶上来**（其中 `dsh-context-imports`、`dsh-code-pill` 已同时降级为 TRAPS，见 §3）：

`@twinsearth/w2m-dsh-plugin`（自带 CLI + 多机 + 自更新，载体 7）· `dsh-plugin-save-token` · `@morlay/better-session`（产品册 `profile/17` 已有一张，注意重复）· `@viztor/dsh-tinyfish`（与 `dsh-tinyfish` 同代码双名，**只取其一**）· `dsh-scnet` · `dsh-qqbot-lite` · `dsh-context-imports` · `@try-works/dsh-stt` · `rolebox` · `@jiesou/dsh-opencode-zen-free-provider` · `dsh-code-pill` · `dsh-web3`

## 3. 降级为 TRAPS（8 条，文档纪律而非载体）

这些"sample"讲的是**安装文档写得好**，不是用了什么载体——不占卡位，进 [`TRAPS`](../practice/TRAPS.md) 与 [`INSTALL`](../install/README.md)：

| 包 | 它教的纪律 |
|---|---|
| `dsh-dream-skin` | 四条通道各配一句坑；发版 24 小时内必须写死版本（已在 `contributing.md:112` 实测确证，晋升 [`TRAPS`](../practice/TRAPS.md) §16） |
| `dsh-ppt-master` | `@latest` 会因 `minimumReleaseAge` 回退到**最旧**版本（同上，见 [`TRAPS`](../practice/TRAPS.md) §16） |
| `dsh-knowledge` | `allowBuilds` 要合并进已有键，别新开第二个（pnpm 11 弃用 `onlyBuiltDependencies` 与 profile 污染见 [`TRAPS`](../practice/TRAPS.md) §17） |
| `dsh-study-mode` | 裸地址被当 tarball，拉回 HTML 导致安装失败 |
| `dsh-context-imports` | 手拷 `node_modules` 会被 loader 静默丢弃 |
| `dsh-ui-harmonizer` | 装完要**硬刷新**，普通刷新不够 |
| `dsh-code-pill` | 刷新页面 ≠ 重新加载客户端模块 |
| `@tianbuyu-wwx/dsh-formatforge` | 四道自检：bundle 注册 / 启动日志行 / HTTP 面 / 冒烟 |

## 4. 被拒（8 个，非生命周期）

`dsh-chat-import`（已产品册卡）· `@perrylink/dsh-plugin-doctor` · `dsh-cool-theme` · `dsh-voice-scribe` · `@doitian/dsh-music` · `dsh-metaphysics`(部分) · `canvas-workbench`（本地生图工作台）· `dsh-opencode-free-models`（模型面板，与 free-models-hub 同族） — 纯能力或界面，无生命周期机制。

## 5. 缺口（下一轮普查方向）

- **已对平（2026-11-01）+ 排期闭环（2026-12-19）**：原始 42 条 = sweep 30 + census 12（`.work/onboarding/fanout/pool-final.json`）。本表 16 + 12 + 8 + 8 = 44 条记录，其中 `dsh-context-imports`、`dsh-code-pill` 在「备选」与「降级」各出现一次，去重正好 **42**。原唯一悬空排期 `sage-mem` 已在 2026-12-19 明确结案暂缓（见 §1），不再保留无主 `待` 项。
- **反例（`negative/`）**现有 **1 张**（`negative/91`，机制对但没人用）。还缺一类：**"装了却永远不生效"的失败样本**——需要在真实用户机器上取证，本册暂无条件。
- **GitHub Releases 载体缺口（载体 8 / 9，Sync 0009 显性化）**：42 个 npm 过门样本里载体 8/9 几乎为空，但 Sync 0008–0009（16,390 条）已冒出三类典型 Releases 分发载体——**`ECNU/EduWork`**（教育垂直桌面发行版，钉 DSH 运行时 + 12 子包随包插件，GitHub Release `v0.4.15`）、**`omnimux-ai/omnimux-client`**（本地 AI 视频工作室桌面发行版，GitHub Release `v2.0.29`）、**`ccch1mneyyy/dsh-Go`**（安卓单 APK 打包 Ubuntu + Node + pnpm + 266 补丁真 DSH 运行时，33,066★）。三者均不经 npm `bundle_sweep` 分发，且目录内 `tarball` 字段已达 **2,840 / 16,390（17.3%）**——**下一轮载体 8/9 普查必须直接从 GitHub Releases 与 `tarball` 列表召回**，不再继续单扫 npm。
- **非 npm 零代码 / MCP / OAuth 配置实践（0007–0009 补充）**：`superdesigndev/treg`（`!!js` 条件门防双 tag）、`Q00/ouroboros`（24 行纯配置 MCP + `dsh-subprocess` 显式 env 转发）、`yikart/AiToEarn`（OAuth 2.1 全套自实现 + 15s mtime 热重同步）均未发 npm 而走 git 直装，核心机制已吸收进 [`CONFIG`](../config/README.md) §1.1 与 [`TRAPS`](../practice/TRAPS.md) §20–§21；若下一轮放开非 npm 源码直审，可按第二道机制门补强“凭据与连接”主题（连同 `dsh-scnet`、`dsh-qqbot-lite`）。
- **Desktop 面**：保留名 carrier 仅 `[DSH]`（`0.3.0-rc.4` E30 复验 CLI 拒 `desktop`、`plugin-Faq1Np55.js:91` 确认 `withFileLock`）；社区壳（`dataelement/dsh-desktop`）为 `[SRC-TARGET]` 源码级、未跑。分界见 [`reference/SURFACES`](../reference/SURFACES.md) 页头。
