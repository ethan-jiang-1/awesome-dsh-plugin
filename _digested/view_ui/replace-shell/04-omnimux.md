---
kind: card
domain: ui
subcategory: replace-shell
repo: omnimux-ai/omnimux-client
commit: 9de85441bceba36fc1d1f269f38e251190041b7e
evidence: 3
status: active
asof: 2026-12-19
npm: none
---

# OmniMux — 基于 DSH 的本地 AI 视频工作室:47 补丁定制桌面壳 + 15 内建插件 + WebCodecs/DAG 管线

> 证据等级:★★★(源码级;`omnimux-ai/omnimux-client@9de85441bceba36fc1d1f269f38e251190041b7e`,2026-12-19;覆盖桌面壳身份/补丁层、Hub 配置及 `omnimux-clip` / `omnimux-market` / `omnimux-workflow` 三大注册表子包源码)。
> 数据截止 `edb224dca`(2026-12-19)。⚠ 星标 **183★** 为 2026-12-19 live 快照实测(见 [`_data/health.md`](../../_data/health.md)),属主仓(发行版本体);发行版不发统一 npm 包(`npm: none`),注册表以 3 个子包条目分计。

![OmniMux 一图总览](04-omnimux.svg)

## 它替谁解决什么问题

电商卖家、跨境内容运营与 UGC 广告主每天需要高频产出商品短视频与批量变体:真人出镜和外包单条成本高,而纯云端剪辑工具通常按条计费并要求把原始素材全部传到第三方云端。他们希望有一套**本地优先、能与 AI Agent 共剪、且可把“选品 → 素材 → 生图/生视频 → 时间轴导出”编成固定流水线**的桌面工作台。

OmniMux 以 DSH `0.3.0-alpha.1` 为底层运行时,在桌面壳外包进 **15 个垂直插件**(覆盖资产库、选品、爆款灵感、社媒发布、浏览器伴侣、视频剪辑、市场面板与 DAG 画布),状态目录独立落在 `~/.omnimux` 不触碰用户已有 `~/.dsh`。其中 `omnimux-clip`(clip 时间轴)、`omnimux-market`(市场面板)、`omnimux-workflow`(DAG 画布)三个子包单独上架 awesome-dsh-plugin 供社区复用。

## 适用面:谁该用、谁别用

- **适合**:电商/UGC 短视频个人卖家与小团队——需要本地时间轴剪辑(浏览器 WebCodecs 渲染导出 MP4,配合本机 FFmpeg 做裁切/响度后处理)、批量变体工作流画布、并愿意配合 BYOK 或 OmniMux Official Route 调用生成模型;对 AGPL-3.0 开源协议或商业双许可无顾虑的使用者。
- **不适合**:要求多人云端协同剪辑的团队(本地文件存储单机架构);计划基于整套客户端二次闭源分发但无意购买商业许可的公司(根仓及 `omnimux-clip`/`omnimux-workflow` 为 AGPL-3.0 + 商业双许可);追求绝对离线零外联且不接受自动检查更新与云端定价刷新的高敏环境;只想在公版 DSH 里单装一个轻量插件的用户(桌面壳、Hub 媒体路由与另外 12 个插件都在整包发行版内)。
- **前置条件**:从官网或 GitHub Releases 安装 macOS/Windows 桌面包(Node `^22.19.0 || >=24.0.0`);需要画面裁切、EBU R128 响度归一化或动效渲染时本机须安装 `ffmpeg`/`ffprobe`(`plugins/plugins/omnimux-clip/src/tools.js:555-558`);生成模型需配置 BYOK 或登录 OmniMux Official Route。

## 业务价值

- **能算清的**:
  - **本地导出链路与 Agent 工具面可核**:`omnimux-clip` 在浏览器侧通过 WebCodecs + `mediabunny` 合成 MP4 并经 Host 校验 MP4 Box 结构落盘,Agent 可通过 `clip_create`/`clip_edit`/`clip_snapshot`/`clip_export` 等 10+ 工具直接操控时间轴,减少导出计费与重复手工切窗。
  - **仓内能力远超注册表 3 条**:`bundle.lock.json:7-113` 实际随包锁定 **15 个本地插件**,覆盖选品、资产、社媒、剪辑、工作流与市场;客户端版本迭代至 `2.0.36`(`app/package.json`),几乎按日提交(最新提交 `2026-12-19`)。
  - **主仓声量**:**183★**(2026-12-19 live 快照实测,pushed `2026-12-19`),属发行版主仓量纲。
- **只是预期**(推断):Agent 协同剪辑的成片质量、数字人/云资产库对广告转化的实际提升、以及 DAG 批量变体对团队产能的提速——均无第三方实测数据。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | 注册表收 **3 个子包**:`omnimux-ai/omnimux-client#omnimux-clip`(tools)、`#omnimux-market`(market)、`#omnimux-workflow`(workflow);仓内 `bundle.lock.json` 实际捆绑 **15 个本地插件** |
| 自述 | 「Open-Source Local AI Video Studio & Editor for E-Commerce & UGC Ads — built on DeepSeek Harness, co-edited by you and your AI Agent」 |
| 星标 | **183★**(2026-12-19 live 快照实测,主仓);`npm: none`(整包走桌面安装包,子包通过 `link:../../plugins/plugins/*` 本地装入) |
| 扩散 | **0**(0009 `delta.py` ③b 无 omnimux 第三方扩散候选) |
| 仓库 commit | `9de85441bceba36fc1d1f269f38e251190041b7e`(2026-12-19,`feat(omnimux-social): add iphone-control external driver adapter and router (#1082)`);桌面壳版本 `2.0.36`(`app/package.json`) |
| 上游基线 | `dsh-version.json:1-16` 钉死 `deepseek-harness` `0.3.0-alpha.1`(channel `next`,commit `741a7ae1a55f760398cf93ae3fd9dbd97cb07e90`,submodule `app/deepseek-harness`),叠加 `app/patches/` 下 **47 个补丁** |
| 许可 | 根仓与 `omnimux-clip` / `omnimux-workflow` 为 **AGPL-3.0 / Commercial 双许可**;`app/package.json` 桌面壳与 `omnimux-market/package.json` 声明 **MIT** |
| 状态与更新 | 状态目录独立隔离于 `~/.omnimux`(`appId: ai.omnimux.desktop`);打包版自动检查 `dl.omnimux.ai/api/desktop/v2` 并校验 Ed25519 签名(`k1`) |

## 它到底是什么

**它是一套以 DSH `0.3.0-alpha.1` 为内核、通过 47 个上游补丁深度改造并绑定 15 个电商/视频插件的商业级垂直桌面发行版。** 源码分为四层:

1. **深度打补丁的桌面壳(`app/dsh-desktop-next/` + `app/patches/`)**:以 git submodule 锁定 `app/deepseek-harness@741a7ae1…`(`dsh-version.json:3-15`),并叠加 47 个 `.patch` 文件定制上游启动、对话、布局、LLM、插件管理器与侧栏。产品身份显式重映射到 `~/.omnimux` 与 `ai.omnimux.desktop`(`app/dsh-desktop-next/src/product-identity.ts:28-36`),不触碰用户原有 `~/.dsh`。
2. **执行中枢插件(`plugins/plugins/omnimux/`)**:负责品牌覆写、BYOK 与 Official Route 路由、参考图对象存储、WebSocket HMR、云端定价目录刷新(`https://omnimux.ai/api/pricing`)与媒体生成接缝(`videoGenerate` / `imageGenerate` / `textComplete`),同时拒绝把 `apiKey`/`token`/`secret` 明文写进普通设置字段(`plugins/plugins/omnimux/src/config.js:82-89`)。
3. **三个上架注册表的核心能力面**:
   - `omnimux-clip`(`0.1.5`):内嵌 OpenReel 编辑器内核的多轨非线性剪辑与 Agent 工具集;
   - `omnimux-market`(`0.2.13-omni.6`,MIT):基于 `@cocofhu/skillhub@v0.2.13` 二次开发的技能/插件/专家/连接器四标签市场面板;
   - `omnimux-workflow`(`1.0.0-rc.6`):React Flow(`@xyflow/react`)无限画布 + 纯文件持久化拓扑 DAG 引擎。
4. **其余 12 个电商垂直插件(`bundle.lock.json`)**:含 `omnimux-analytics`、`omnimux-assets`、`omnimux-bots`、`omnimux-browser`、`omnimux-influencer`、`omnimux-inspiration`、`omnimux-products`、`omnimux-social`、`omnimux-tiktok-selection`、`omnimux-video`、`omnimux-viewer` 及核心 `omnimux`——它们构成完整工作室体验,未单独上架 awesome-dsh-plugin。

## 怎么接进 DSH

- **整包运行(主路径)**:桌面壳通过 `app/dsh-desktop-next/cordis.patch.yml:19-60` 调整组合树——关闭上游 `desktop-product-telemetry` / `product-analytics`(`:23-26`),将 `session-log-deepseek` 默认置 `enabled: false`(`:30-32`),禁用官方 `client-hmr` 以让位给 OmniMux 自建 WebSocket HMR(`:38-40`),禁用 `office-kit`/`skill-office` 省去 305 MB `libreoffice-kit`(`:50-55`),并把 `@deepseek-ai/dsh-plugin-market` 默认索引源预配为 `https://dl.omnimux.ai/plugins/dsh-index.json` 优先、社区源 `realguan/dsh-plugin-market` 兜底(`app/dsh-desktop-next/src/profile-plugin-market.ts:15-26`)。
- **三子包单独接入(次路径)**:`omnimux-clip`、`omnimux-market`、`omnimux-workflow` 均含标准的 `dsh.bundle.patch: "./cordis.patch.yml"`(各 3 行单条 `insert`)与 `dsh.client` 声明(`platform: "web"`),`peerDependencies` 兼容 `0.1.0-rc.6` 至 `0.3.0-alpha.1`。但在公版 DSH 中单装时:
  - `omnimux-workflow` 若探测不到 Hub 的 `videoGenerate`/`imageGenerate`/`textComplete` 接缝会退回到 mock gateway(`plugins/plugins/omnimux-workflow/src/index.ts:7-9`);
  - `omnimux-clip` 的媒体库/选品库/Hub FFmpeg 解析器同样通过 `ctx.get('assetLibrary'|'productsLibrary'|'ffmpegResolver')` 懒探测(`plugins/plugins/omnimux-clip/src/index.js:45-50`)。

## 关键实现

| 模块 | 关键源码路径与行号 | 机制要点 |
|---|---|---|
| 桌面身份、更新与遥测裁切 | `dsh-version.json:3-15`; `app/dsh-desktop-next/src/product-identity.ts:28-36,78-90`; `app/dsh-desktop-next/cordis.patch.yml:23-60`; `src/update-checker.ts:23` | 隔离 `~/.omnimux`;打包版启动 60s 后及每 6h 请求 `dl.omnimux.ai/api/desktop/version-stable.json`(附随机 `X-DSH-Desktop-Installation-Id`);v2 更新包强制验证 Ed25519 公钥 `k1`;关闭上游桌面产品遥测与 `office-kit`,保留 `session-telemetry` 默认 `FEEDBACK_ONLY`(`PRIVACY.md:115-116`) |
| `omnimux-clip` 混合本地导出与 Agent 共剪 | `plugins/plugins/omnimux-clip/src/index.js:19-20,42-160`; `src/tools.js:302-558`; `src/client/live/native-export.ts:35,90-99`; `src/client/openreel/core/export/export-engine.ts:188-252`; `src/client/openreel/core/video/video-effects-engine.ts:488-494,685`; `src/export-jobs.js:109-140`; `src/motion/ffmpegPipe.js:21,78-83` | 注入 `tools` + `systemPrompt`(`clip:ops`)并暴露 `clipEditor` seam 与 `clip_create/open/get/edit/view/snapshot/diagnostics/export/analyze/motion_clip` 工具;渲染侧走内嵌 OpenReel + **WebCodecs(`VideoEncoder`/`AudioEncoder`)+ `mediabunny`** 合成 MP4 并回传 Host 校验 `ftyp`/`moov`/`mdat` Box。**源码实证的边界**:`video-effects-engine.ts:685` 明注 WebGPU 特效管线存在渲染缺陷、当前退回 CPU;而画幅裁切、EBU R128 响度归一化与动效渲染实际依赖本机 **FFmpeg/FFprobe** |
| `omnimux-market` 市场面板与安全安装 | `plugins/plugins/omnimux-market/THIRD_PARTY_NOTICES.md:1-8`; `src/host.ts:70-71,125-140`; `src/plugin-market.ts:100-126,257-345`; `src/dsh-cli.ts:1-18`; `src/local-api.ts:1023`; `app/dsh-desktop-next/src/profile-plugin-market.ts:15-26`; `src/client/market-toggle/markets.ts:82,127` | Fork 自 `@cocofhu/skillhub@v0.2.13`(MIT),默认技能 API 为 `https://api.skillhub.cn`(聚合 `custom`/`workbuddy`/`skillhub`),市场资产走 `https://dl.omnimux.ai/market`;插件安装请求 `/api/v1/plugins/{owner}/{name}/install-plan`,拒绝 `--force`/`-f`、限死 `profile === 'web'`、强校验 commit-pinned `github:<owner>/<repo>#<sha>` 与 `headSha` 一致后,经全局串行锁由 Host 进程 `spawn('dsh plugin')` 执行;桌面层另配双索引源(`dl.omnimux.ai` 优先 + 社区 `realguan` 兜底,并可切 `api.dshfind.com`) |
| `omnimux-workflow` 纯文件 DAG 引擎 | `plugins/plugins/omnimux-workflow/src/index.ts:7-39`; `src/workflow/execution/subgraph.ts:5-13`; `ExecutionScheduler.ts:5-15,27`; `executionStore.ts:1-12`; `executionRecovery.ts:1-60`; `stepCheckpoint.ts:32-80` | 移植自 Gxgen 的独立 DAG 运行时(**与 DSH 原生会话持久化平行,非复用关系**):支持 `full` / `subset`(传递上游闭包)/ `single`(复用上游产物)三种子图模式;按拓扑层受 `maxParallel` 并发调度,支持暂停/恢复/单步调试与 500ms 防抖落盘;状态原子写入 `$DSH_HOME/omnimux/workflow/executions/<id>/{execution.json,dag-state.json}`;重启时由 `executionRecovery.ts` 恢复或结算超时节点,并配 `CheckpointManager` 节点指纹缓存 |
| Hub 云配置与隐私边界 | `plugins/plugins/omnimux/src/config.js:26-41,82-89`; `src/auth/omnimux-auth.js:4`; `src/catalog/cloud/config.js:11-21`; `PRIVACY.md:31-59,93-116` | `siteBaseUrl` 默认 `https://omnimux.ai`,定价/会员目录默认 `remote: true`(6h TTL 请求 `/api/pricing`,离线回退随包快照);登录 Official Route 或浏览内置云资产时请求经 OmniMux 网关,BYOK 直连用户自配端点 |

## 为什么它突出

- **商业化垂直发行版完整样本**:不同于纯插件或单点 TUI,它把 DSH 包装为完整商业桌面工作室(独立品牌身份 `~/.omnimux`、Ed25519 签名更新流、AGPL/商业双许可、官网与多平台社区),仓内一次性集成 15 个垂直插件与 47 个上游补丁。
- **工程化密度高**:发版至 `2.0.36`,单仓同时维护时间轴剪辑(OpenReel + WebCodecs + FFmpeg 混合管线)、文件级 DAG 断点恢复引擎(含原子写与重启结算)与自研市场安全安装校验(`install-plan` 禁 `--force` + commit SHA 钉死)。
- **分发入口多源化**:在客户端层显式引入自有审核索引(`dl.omnimux.ai/plugins/dsh-index.json`)并与社区索引及 `omnimux-market`(SkillHub 二开)并行,使 DSH 生态分发不再依赖单一市场源。

## 代价与边界

- **47 个上游补丁 + alpha 基线的升级债**:客户端钉在非稳定版 `DSH 0.3.0-alpha.1` 并维护 47 个 `.patch` 文件(`app/patches/`),每次跟随上游版本升级都要逐一重放并审计补丁冲突(`scripts/desktop-patch-audit.mjs`)。
- **AGPL-3.0 许可传染与混合许可边界**:根仓与 `omnimux-clip`/`omnimux-workflow` 为 AGPL-3.0 / 商业双许可,二次闭源分发须购商业授权;仅桌面壳 `app/package.json` 与 `omnimux-market` 为 MIT,复用代码前须逐包核对 `LICENSE`/`NOTICE`。
- **“local-first”不等于零外联与零外部二进制**:
  - 打包版自动每 6 小时请求 `dl.omnimux.ai` 检查版本(带随机 `X-DSH-Desktop-Installation-Id`);Hub 默认远程拉取 `omnimux.ai/api/pricing`;市场面板默认连 `api.skillhub.cn` 与 `dl.omnimux.ai`;使用 Official Route、云资产或社媒发布时数据必然经过对应云端。
  - `omnimux-clip` 的 WebGPU 特效管线目前注释回退 CPU(`video-effects-engine.ts:685`),且画幅裁切/响度归一化/动效渲染依赖本机另装 **FFmpeg/FFprobe**。
- **单装 3 子包拿不到完整体验**:注册表只收 3 个子包,且 `omnimux-workflow` 缺少 Hub 媒体生成接缝时退回 mock gateway;主仓 **183★** 属于整套发行版而非单个子包。
- **上游遥测仍保留默认 `FEEDBACK_ONLY`**:`PRIVACY.md:116` 明示仅关闭了桌面产品遥测与 `session-log-deepseek` 默认开关,要彻底禁绝上游会话反馈需用户自设 `DSH_TELEMETRY_DISABLED=1`。

## 可信度与复现

- **读了**:`package.json`、`dsh-version.json`、`bundle.lock.json`、`PROVENANCE.json`、`PRIVACY.md`、`app/package.json`、`app/patches/` 清单(47 项)、`app/dsh-desktop-next/{cordis.patch.yml,src/product-identity.ts,src/profile-plugin-market.ts,src/update-checker.ts,src/client/market-toggle/markets.ts}`、`plugins/plugins/omnimux/src/{config.js,auth/omnimux-auth.js,official/config.js,catalog/cloud/config.js}`、`plugins/plugins/omnimux-clip/{package.json,cordis.patch.yml,src/index.js,src/tools.js,src/export-jobs.js,src/client/live/native-export.ts,src/client/openreel/core/export/export-engine.ts,src/client/openreel/core/video/video-effects-engine.ts,src/motion/ffmpegPipe.js}`、`plugins/plugins/omnimux-market/{package.json,cordis.patch.yml,THIRD_PARTY_NOTICES.md,src/host.ts,src/plugin-market.ts,src/dsh-cli.ts,src/local-api.ts}`、`plugins/plugins/omnimux-workflow/{package.json,cordis.patch.yml,src/index.ts,src/workflow/execution/{subgraph.ts,ExecutionScheduler.ts,executionStore.ts,executionRecovery.ts,stepCheckpoint.ts}}`。
- **没读**:47 个 `.patch` 文件逐行 diff、其余 11 个垂直业务插件(`omnimux-social`/`omnimux-tiktok-selection` 等)源码、以及构建后的 Electron 安装包实跑。

```sh
git clone --depth 1 https://github.com/omnimux-ai/omnimux-client.git /tmp/omnimux
git -C /tmp/omnimux rev-parse HEAD                                # 9de85441bceba36fc1d1f269f38e251190041b7e
cat /tmp/omnimux/dsh-version.json                                 # DSH 0.3.0-alpha.1 @ 741a7ae1…
ls /tmp/omnimux/app/patches/ | wc -l                              # 47 个上游补丁
ls /tmp/omnimux/plugins/plugins/ | wc -l                          # 15 个本地插件
ls data/plugins/ | grep -c '^omnimux-ai__omnimux-client'          # 3 个注册表子包条目
```

## 待验证

1. **三子包在公版 DSH 的独立安装体验**:本次未在干净公版 DSH profile 实跑 `omnimux-clip`/`omnimux-market`/`omnimux-workflow` 独立安装,需实测无 `omnimux` Hub 时各自降级提示是否清晰。
2. **WebCodecs 导出与 FFmpeg 后处理实机表现**:未在 macOS/Windows 实跑大分辨率多轨时间轴导出,CPU 回退对特效预览帧率与导出耗时的真实影响待测。
3. **47 个补丁的侵入深度**:未逐个审计 `app/patches/*.patch` 是仅做 UI 样式微调还是修改了 DSH 权限/沙箱/会话核心逻辑。
4. **公版与商业服务的边界变化**:`omnimux.ai` Official Route 的计费、云资产留存与跨境路由依赖线上服务端实现,源码库本身不含后端运维仓(`PROVENANCE.json:25` 明示运营材料在私有仓库)。
