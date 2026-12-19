# ③ anchors — 锚候选与明星

> **本期区间**:`9dd2d8e54`(2026-12-04,14,730 条)→ `edb224dca`(2026-12-19,16,390 条 / 15,788 唯一仓)。
> **实时声量快照**:**2026-12-19 全三层实采**——[`stars-2026-12-19.json`](../ecosystem/_snapshots/stars-2026-12-19.json)(**15,652/15,788 唯一仓 = 99.1%**)、[`live-2026-12-19.json`](../ecosystem/_snapshots/live-2026-12-19.json)(**136/137 仓**,全部 74 卡零缺失 / **57/71 已发布包**单源 `api.npmjs.org` 月下载)、[`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`](../ecosystem/_snapshots/radar-9dd2d8e54-to-edb224dca-2026-12-19.json)(99.8%)与补采 [`radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json`](../ecosystem/_snapshots/radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json)(98.7%)。旧的 2026-08-19 冻结边车仅保留作历史对照。
> **复现**:`python3 _digested/ecosystem/delta.py 9dd2d8e54 edb224dca`(③b 22 锚候选与跨期 Δ)+ `python3 _digested/ecosystem/live_probe.py --asof 2026-12-19` + `python3 _digested/ecosystem/radar_probe.py --all-stars --asof 2026-12-19`。口径见 [`_method/02`](../_method/02-anchor-metrics.md),证据等级见 [`../AGENTS.md`](../AGENTS.md) §一 底线 3。

## 两轴:声量 × 扩散(锚候选 / 明星)

星标是**声量**(极易受主项目背书或激励机制稀释,例如 `dsh-our-free-model` 的 99.9k★ 背后是 12h Star-for-Inference 鉴权门禁),第三方代码级依赖/复用是**真扩散**(先按 `delta.py` ③b 现算原始候选,再由源码卡逐条剔除同名碰撞)。两轴兼高且形成协议/服务复用的是**真锚**;只有声量高的是**明星**;直接拿走源码验证干货见 [④ leverage](04-leverage.md)。

| 对象 | 实时声量(2026-12-19 `live` / 单源 npm) | 扩散(0009 ③b 原始候选 [Δ] → 卡内源码判定) | 判定 | 单卡 |
|------|----------------------------------------|--------------------------------------------|------|------|
| `DSH-better-sidebar` | **5,526★*** / **331,403/月** | **74(+4)**(1 同名 + 73 描述)→ 强扩散生态,版本化 `betterSidebar` 服务表 | **平台级真锚**:右栏原生 Tab/Viewer 注册表 | [enhance-shell/01](../view_ui/enhance-shell/01-better-sidebar.md) ★★★ |
| `dsh-market` | **15,093★** / **1,171,321/月** | **32(+5)**(23 同名 + 9 描述)→ 分发总轨 + 双契约(`market` + v1 HTTP) | **原生分发总锚**:全生态最高月下载纯 DSH 插件 | [toolchain-meta/02](../view_tools/toolchain-meta/02-dsh-market.md) ★★★ |
| `dsh-im` | **4,146★** / **113,516/月** | **29(+2)**(16 同名 + 13 描述)→ 逐条核实 **14 家真采纳**(10 D2 伴生 + 4 分叉) | **IM 轨道真锚**:`ctx.provide('dshIm')` 14 通道底座 | [im-personal-hubs/03](../view_personal_agent/im-personal-hubs/03-dsh-im.md) ★★★ |
| `dsh-qqbot` | **688★** / **32,025/月** | 16 第三方命中 → 逐条核实 **10 家真衍生/扩展**(6 外挂补丁 + 4 分叉) | **0009 原生头号新苗 / 渠道锚**:无 `ctx.provide` 致下游猴补 | [im-personal-hubs/04](../view_personal_agent/im-personal-hubs/04-dsh-qqbot.md) ★★★ |
| `dsh-superagent`(上游) | 不在注册表 | **20(+0)**(15 同名 + 5 描述)→ 实装 **17 个注册表成员**(7 D1 + **4 D2** + 6 D3);0009 新增外部真 D2 `biz-ai-bridge-source` | **品类定义者**:Source/Policy/Ticket 语义,D2 首次出现外部复用 | [view_proactive_agent](../view_proactive_agent/README.md) ★★★(7 卡) |
| `hindsight` | 75,000★* / **106,405/月** | **15(+1)**(12 同名 + 3 描述;org 更名 `hindsightai`)→ 服务端 API + `~/.hindsight` 收敛 | **记忆标准候选**:同名管理壳持续扩张 | [host-backed/01](../view_memory/host-backed/01-hindsight.md) ★★★ |
| `dsh-genui` | **1,172★** / **60,443/月** | **30(+0)**(5 同名 + 25 描述)→ 依赖/伴生 + 同类 + 互操作并存 | **内联 UI 协议候选**:声明式 JSON + 按需 Skill | [inline-genui/01](../view_ui/inline-genui/01-genui.md) ★★★ |
| `dsh-agent-teams` | **3,390★** / **72,237/月** | 2(-1)③b 命中 → 卡内实核 **6 条真衍生/硬依赖**;DSH `0.3.0` 原生 `dsh-agent-team` 毕业 | **workflow 协作真锚**:社区协议反哺宿主原生化 | [multi-agent/01](../view_workflow/multi-agent/01-agent-teams.md) ★★★ |
| `dsh-context` | **5,660★** / **545,197/月** | **70(+4)**(67 同名 + 3 描述)→ **同名多为泛前缀碰撞**,描述命中含真实引用 | **用量超级声量锚**:54.5 万月下载,注意拆清命名碰撞 | [enhance-shell/07](../view_ui/enhance-shell/07-dsh-context.md) ★★★ |
| `omdsh-dev/dsh-browser` | 1,250★* / —(`private`) | **51(+3)**(48 同名 + 3 描述)→ **同名多为泛品类碰撞**,核实 3 个子路径分叉 + 2 个改写伴生 | **浏览器协议参考锚**:紧钉 `0.3.0-rc.1`,27 原生工具 | [automation-bridge/02](../view_browser/automation-bridge/02-dsh-browser.md) ★★★ |
| `dsh-TUI` | **9,213★** / **72,412/月** | **9(+0)**(5 同名 + 4 描述)→ 换壳路线原生头号标杆 | **换壳声量锚 / 扩散苗子** | [replace-shell/01](../view_ui/replace-shell/01-dsh-tui.md) ★★★ |
| `dsh-our-free-model` | **99,895★** / **55,738/月** | 8 个注册表伴生插件(配额接管/余额挂件等) | **全库最高星原生仓(⚠ Star-for-Inference 门禁)**:12h 校验 Star 拉高星标比(34.4:1) | [free-providers/01](../view_model/free-providers/01-dsh-our-free-model.md) ★★★ |
| `dsh-connect-workbuddy` | **2,746★** / **190,344/月** | 3 个强耦合衍生(118 条 `workbuddy` 提及内) | **订阅桥接高下载锚**:19 万月下载,CN/Global 双路由 | [provider-connect/01](../view_model/provider-connect/01-dsh-connect-workbuddy.md) ★★★ |
| `dsh-free-search` | **2,263★** / **187,598/月** | 0(单仓自洽) | **联网检索原生第一锚**:18.8 万月下载,运行时接管 `ctx.web` | [search-web/01](../view_browser/search-web/01-dsh-free-search.md) ★★★ |
| `dsh-ops` | **6,456★** / **152,503/月** | 1 双向伴生(`dsh-win-pwsh7`) | **tools 原生第一锚**:15.3 万月下载,Rust 无 unsafe 能力句柄 | [single-purpose/06](../view_tools/single-purpose/06-dsh-ops.md) ★★★ |
| `dsh-mnemon` | **1,288★** / **169,218/月** | **7(+0)** 描述候选 → 卡内 4 条硬衍生 | **本地记忆原生头号锚**:16.9 万月下载 | [local-store/01](../view_memory/local-store/01-dsh-mnemon.md) ★★★ |
| `billion-context` | 9,556★* / **3,076,174/月** | **9(-1)**(2 同名 + 7 描述) | **代理层超级明星**:主项目跨宿主 308 万月下载 | [compression/01](../view_session/compression/01-billion-context.md) ★★★ |
| `OpenViking` | 43,854★* / **43,981/月** | **6(+2)**(4 同名 + 2 描述) | **对接基线(0009 升格 ★★★)**:未成第三方协议标准 | [host-backed/02](../view_memory/host-backed/02-openviking.md) ★★★ |
| `DS-Bot`(未入库) | **10,771★** / **95,103/月** | **5(+0)** 描述候选(`dsh-im` 等原生桥接 `/api/bot`) | **个人 Agent 伴生协议锚**:未入注册表却已形成跨包契约 | [bot-teams/01](../view_personal_agent/bot-teams/01-ds-bot.md) ★★★ |
| `dsh-infinite-gen-5` | **5,150★** / —(ZIP) | 1 伴生(`dsh-ig5-badge-hider`) | **session 原生第一明星(⚠ 转向)**:已从提示词转向逆向工作台+被动压缩 DAG | [compression/02](../view_session/compression/02-dsh-infinite-gen.md) ★★★ |
| `BrowserSkill` | 11,157★* / **50,792/月** | 0 | **跨宿主浏览器明星**:主仓 Rust+MV3,DSH 侧 v0.7.1 瘦身为纯 Skill | [automation-bridge/01](../view_browser/automation-bridge/01-browserskill.md) ★★★ |
| `AiToEarn` / `treg` / `ouroboros` | 30,459★* / 11,110★* / 6,450★* | **0**(`treg` 3 条全为 `RestRegular` 子串假阳性) | **典型跨宿主明星,非锚** | [AiToEarn](../view_tools/integration-bridge/02-aitoearn.md) · [treg](../view_tools/single-purpose/01-treg.md) · [ouroboros](../view_workflow/external-engine/01-ouroboros.md) ★★★ |

*(\* = 仓库建于 `2026-08-13` 之前、属跨宿主主项目或早于目录的 monorepo 背书,不代表 DSH 适配层独立热度。)*

## 一屏答案

1. **按「真实月下载 + 第三方采纳」双轴看,DSH 原生基础设施已浮出六条超级轨道**:插件分发 `dsh-market`(117 万/月,32 候选)、用量驾驶舱 `dsh-context`(54.5 万/月)、右栏平台 `better-sidebar`(33.1 万/月,74 候选)、订阅桥接 `dsh-connect-workbuddy`(19 万/月)、联网检索 `dsh-free-search`(18.8 万/月)、本地记忆 `dsh-mnemon`(16.9 万/月)与能力工具箱 `dsh-ops`(15.3 万/月),再加上 IM 双轨 `dsh-im`(11.4 万/月,14 家真采纳)与 `dsh-qqbot`(3.2 万/月,10 家衍生)。
2. **「候选 ≠ 采纳」在 0009 扩词后更为刺眼**:`dsh-context`(70 候选)与 `omdsh-dev/dsh-browser`(51 候选)的绝大多数同名命中实为泛品类命名碰撞(`dsh-context-*` / `dsh-browser-*`),而非代码级依赖;与之对照,`dsh-im`(29 命中里 14 家实装)与 `dsh-qqbot`(16 命中里 10 家实装)是真扩散。
3. **万星原生仓背后的真实成因必须拆源码**:全库第二高星、原生第一的 `Ebony-Vinyl/dsh-our-free-model`(99,895★)并非普通口碑传播,而是其共付网关每 12h 强制校验 GitHub Star 才给推理(Star-for-Inference);`Minglink/dsh-infinite-gen-5`(5,150★)则已彻底脱离注册表旧描述转向逆向工作台——这两起案例证明只看 `data/plugins/*.yml` 与星标做判断极易失真。
4. **0009 完成了千星原生锚的集中补课**:新增 `view_browser`、`view_model` 两册并补齐 `dsh-market`、`dsh-ops`、`dsh-context`、`dsh-im`、`dsh-qqbot`、`dsh-infinite-gen-5`、`biz-ai-bridge-source` 共 13 张 ★★★ 源码卡,同时把 `OpenViking`、`EduWork`、`omnimux` 全部升格为 ★★★。

## 全 23 类实时头部总览(2026-12-19 全库 15,652/15,788 仓实采,覆盖率 99.1%)

> `*` 标注仓库创建于 `2026-08-13` 之前(大概率属跨宿主主项目或早于目录的 monorepo 背书);其余为 `2026-08-13` 及以后建仓的 DSH 原生项目。仅列每类按唯一仓库去重后的 Top 3(必要时附注类内第一原生锚);未立卡项均视为 ★ 级线索。

| 类目(条目数) | 实时星标头部 Top 3(`stars-2026-12-19.json`) | 判读与领域册 |
|--------------|----------------------------------------------|--------------|
| `ui`(3,274) | `zhu1090093659/dsh-web#packages/dsh-task-board` 10,862\* · [`ccch1mneyyy/dsh-TUI`](../view_ui/replace-shell/01-dsh-tui.md) **9,213** · `MeteorNOX/DeepSeek-Balance-Whale-Widget` 7,687(另 [`better-sidebar`](../view_ui/enhance-shell/01-better-sidebar.md) 5,526\* 扩散第一) | 最大盘子且 0009 反超加速;见 [view_ui](../view_ui/README.md)(13 卡 ★★★) |
| `tools`(2,408) | `Tencent/WeKnora#dsh-weknora` 39,703\* · `DayuanJiang/next-ai-draw-io#dsh-plugin` 37,631\* · [`yikart/AiToEarn`](../view_tools/integration-bridge/02-aitoearn.md) 30,455\*(原生第一 [`T-Auto/dsh-ops`](../view_tools/single-purpose/06-dsh-ops.md) **6,456**) | 前四仍为跨宿主万星仓,原生头号 `dsh-ops` 已立卡;见 [view_tools](../view_tools/README.md)(10 卡 ★★★) |
| `session`(1,293) | [`ranxianglei/billion-context`](../view_session/compression/01-billion-context.md) 9,555\* · [`Minglink/dsh-infinite-gen-5`](../view_session/compression/02-dsh-infinite-gen.md) **5,150**(注册表旧名 `-4`) · `liangmianya/dsh-synapse` 1,331 | 头部双雄均已立 ★★★ 卡,插件接口层仍无共享协议;见 [view_session](../view_session/README.md)(8 卡 ★★★) |
| `workflow`(1,074) | `loopx-project/loopx#dsh-loopx-plugin` 6,876\* · [`Q00/ouroboros`](../view_workflow/external-engine/01-ouroboros.md) 6,450\* · `chuspeeism/dashi-taskboard` 3,605\*(原生第一 [`dsh-agent-teams`](../view_workflow/multi-agent/01-agent-teams.md) **3,390**) | 正式破千且并列提速最快(+0.2pp);见 [view_workflow](../view_workflow/README.md)(8 卡 ★★★) |
| `dev`(886) | `yjh051108/dsh-routing-suite` **6,991** · `strukto-ai/mirage#dsh` 4,062\* · `first-fluke/oh-my-agent#dsh` 1,519\* | 候补大类,`dsh-routing-suite` 为下轮头号核源候选 |
| `usage`(854) | [`bowenliang123/dsh-context`](../view_ui/enhance-shell/07-dsh-context.md) **5,659** · `Han-1413141/dsh-cost-meter` 862 · `wssfk12138/dsh-damage-pulse` 290 | 单锚断层明显,头号锚 `dsh-context` 已入 `view_ui/enhance-shell` |
| `model`(829) | [`Ebony-Vinyl/dsh-our-free-model`](../view_model/free-providers/01-dsh-our-free-model.md) **99,881** · [`dingminhua/dsh-connect-workbuddy`](../view_model/provider-connect/01-dsh-connect-workbuddy.md) **2,745** · [`Alice-Marx/dsh-model-router`](../view_model/routing-gateway/01-dsh-model-router.md) **1,038** | **0009 正式独立成册**,前三强全部立 ★★★ 卡;见 [view_model](../view_model/README.md)(3 卡 ★★★) |
| `memory`(667) | [`hindsightai/hindsight`](../view_memory/host-backed/01-hindsight.md) 74,996\* · [`volcengine/OpenViking`](../view_memory/host-backed/02-openviking.md) 43,854\* · `MemTensor/MemOS` 12,675\*(原生第一 [`dsh-mnemon`](../view_memory/local-store/01-dsh-mnemon.md) **1,288**) | `OpenViking` 升格 ★★★,全册 8 卡全 ★★★;见 [view_memory](../view_memory/README.md) |
| `skill`(596) | `tw93/Mole#mole` 78,469\* · `zhu1090093659/dsh-web#packages/dsh-skill-explorer` 10,862\* · `QingYunA/answer-me-with-html` **7,037**(另 `iflytek/skillhub` 5,582\*) | 讯飞等机构入场,`answer-me-with-html` 7k★ 待下轮核源 |
| `theme`(586) | `elysia395/dsh-wallpaper-engine` **10,216** · `Small-tailqwq/dsh-deep-whale#maid-atelier` **3,210** · `Nwflower/dsh-claude-style` 890 | 原生破万星但零扩散(注意 `dsh-wallpaper-engine` 含 HTTP 无鉴权披露) |
| `fun`(543) | `PC2005-cloud/dsh-pet#dsh-pet` **7,322** · `flizzywine/dsh-tavern#dsh-tavern` **2,038** · `Alterssss/dsh-bili-whale` 1,201 | 陪伴/桌宠高星稳定(`dsh-pet` 含 HTTP 无鉴权披露) |
| `notify`(504) | [`xmanrui/dsh-im`](../view_personal_agent/im-personal-hubs/03-dsh-im.md) **4,146** · `shaobeichen/dsh-pocket` **3,370** · `c1overzz/dsh-bili-scroll` 1,527(另 [`dsh-qqbot`](../view_personal_agent/im-personal-hubs/04-dsh-qqbot.md) 688★/32k 月下载) | IM 双轨(`dsh-im` + `dsh-qqbot`)已入 [view_personal_agent](../view_personal_agent/README.md) |
| `remote`(446) | `zhu1090093659/dsh-web#packages/dsh-remote-web-ui` 10,862\* · `liguobao/ds-harness-remote` **4,883** · `saya-ch/dsh-mobile` 1,126 | `ds-harness-remote` 逼近 5k★,下轮重点观察 |
| `security`(425) | `kenryu42/cc-safety-net` 2,260\* · `ADWMC/helm-d#helmd` **2,001** · `SeaOf0/dsh-redteam-model` 954 | 机制深挖见 [`_leverage/leverage/lever-draw-limit`](../../_leverage/leverage/lever-draw-limit/README.md) |
| `docs`(341) | `tt-a1i/archify#integrations/deepseek-harness` **112,291\*** · `dream-num/dsh-univer-office` 813 · `Roland0511/dsh-marktext` 686 | 全库最高星主仓(`archify` 11.2 万★*) |
| `browser`(297) | [`Tencent/BrowserSkill`](../view_browser/automation-bridge/01-browserskill.md) 11,156\* · [`DDDMUC/dsh-free-search`](../view_browser/search-web/01-dsh-free-search.md) **2,258** · [`omdsh-dev/dsh-browser`](../view_browser/automation-bridge/02-dsh-browser.md) 1,250\* | **0009 正式独立成跨域专题册**,前三强全部立 ★★★ 卡;见 [view_browser](../view_browser/README.md) |
| `vision`(277) | `liustack/modlens` 5,201\* · `ysr666/dsh-vision-router` 1,330 · `kingcharleslzy-ai/dsh-qwen-studio` 1,178 | 头部三仓均破千星 |
| `git`(243) | `zhu1090093659/dsh-web#packages/dsh-git-graph` 10,862\* · `Akimiya-z/codex-guard#dsh` 124 · `xbzbing/dsh-git-panel` 77 | 除 `dsh-web` 子包外普遍长尾 |
| `voice`(238) | `Yuuyuko-uu/dsh-tts-bridge` 280 · `Fishsb/dsh-voice-prompt-enhancer` 143 · `cloudoyx/any-audio` 99 | 持续小盘长尾 |
| `identity`(192) | `kingcharleslzy-ai/dsh-purge` **20,277** · `aureth-labs/dsh-aurabot-qq` 866 · [`ECNU/EduWork#dsh-oidc`](../view_ui/replace-shell/03-eduwork.md) 502 | `dsh-purge` 冲至 2 万★(6,174f,下轮核源),`identity` HTTP 无鉴权渗透率全库最高(11.98%) |
| `market`(187) | [`dsh-market/dsh-market`](../view_tools/toolchain-meta/02-dsh-market.md) **15,092** · `zhu1090093659/dsh-web#packages/dsh-plugin-manager` 10,862\* · `LivXue/dsh-plugin-shop#dsh-plugin-shop` 614 | 超级流量总轨 `dsh-market` 已入 [view_tools/toolchain-meta/02](../view_tools/toolchain-meta/02-dsh-market.md) |
| `agi`(139) | `FuRongJun-1999/dsh-memory` 809 · [`chenkezhen480/dsh-world`](../view_personal_agent/cross-device-agents/04-dsh-world.md) **667** · `Clearailhc/clearai-dsh` 643 | `dsh-world` 0008 入库本类(25.9k 月下载) |
| `wsl`(91) | `6Mikao9/dsh-wsl-workspace` 128 · `Big-Dao/dsh-plugin-wsl-env` 22 · `XINY11451/dsh-wsl` 21 | 零增长小类 |

*(异常星/fork 比提醒:除已查实的 `dsh-our-free-model` 34.4:1 外,如 `helloHub1212/dsh-windows-mcp` 3,953★/26f = 152:1、`meka-im/google-trends-for-agent` 698★/4f = 174.5:1 均呈极端星/fork 偏斜;未经源码与下载交叉核验前,所有未立卡高星条目仅视为 ★ 级线索。)*

## 下轮优先跟进

1. **剩余万星/五千星原生仓核源**:`kingcharleslzy-ai/dsh-purge`(20,277★ / 6,174f)、`elysia395/dsh-wallpaper-engine`(10,216★)、`QingYunA/answer-me-with-html`(7,037★)、`yjh051108/dsh-routing-suite`(6,991★)、`liguobao/ds-harness-remote`(4,883★)。
2. **高下载新苗复核**:0008/0009 雷达浮出的 `LarryE135/dsh-flash-presets`(12,846/月)、`mochi-fish/dsh-fish`(22,921/月)、`beacon-ai-labs/dsh-explore`(6,653/月)、`littlechenliya/teamlead`(4,490/月)与 `regrevia/Oxrail`(3,093/月)。
3. **持续跟踪 `dsh-market` / `dsh-im` / `dsh-qqbot` / `dsh-superagent` 四条协议轨道的下游实装演化**。
