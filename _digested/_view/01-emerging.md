# ① emerging — 什么冒出来了

> **本期区间**:`9dd2d8e54`(2026-12-04,14,730 条 / 14,174 仓)→ `edb224dca`(2026-12-19,16,390 条 / 15,788 仓),15 天净 **+1,660 条(+1,614 仓)**(文件级口径:新增 1,789 / 删除 129 / 原地改类 5)。
> **实时雷达**:**双波补齐(2026-12-19 实测)**——本期 0009 雷达 [`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`](../ecosystem/_snapshots/radar-9dd2d8e54-to-edb224dca-2026-12-19.json) 覆盖 **1,746/1,749 唯一仓(99.8%,0 错误;≥30★ 共 20 个,已发 npm 13 个)**;同时补采了上期 0008 空缺雷达 [`radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json`](../ecosystem/_snapshots/radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json)(覆盖 **1,567/1,588 = 98.7%,0 错误;≥30★ 共 28 个,已发 npm 20 个**)。
> **复现**:`python3 _digested/ecosystem/delta.py 9dd2d8e54 edb224dca` + `python3 _digested/ecosystem/radar_probe.py --delta 9dd2d8e54 edb224dca --asof 2026-12-19` + `python3 _digested/ecosystem/radar_probe.py --delta 8f1a1800e 9dd2d8e54 --asof 2026-12-19`。

## 一屏答案

1. **0009 波原生头号新苗子是官方级 QQ 轨道 `tencent-connect/dsh-qqbot`(`688★ / 89f / 32,025 月下载`)**,且已形成 10 家第三方扩展/衍生([已立 ★★★ 卡](../view_personal_agent/im-personal-hubs/04-dsh-qqbot.md));紧随其后的高星/高下载新苗包括 `lili-luo/dsh-plugin-bundle`(373★)、`Dataojitori/horon`(288★* / 1,879/月)、`angel291592/dsh-myintent`(121★)、`kanghelyu/dsh-deepseek-flow`(113★)、`beacon-ai-labs/dsh-explore`(66★ / 6,653/月)、`littlechenliya/teamlead`(74★ / 4,490/月)、`regrevia/Oxrail`(74★ / 3,093/月)与 `Tencent/workrally-for-dsh`(33★ / 3,189/月)。
2. **新作者群体与批量形态再验证(`delta.py` 截断缺陷已修)**:本期共 **1,035 个全新 owner**,其中 **147 个**一进来就 ≥2 条(单条新 owner 888 个;0008 期修正后实为 126/971,此前误报 25 系 `most_common(40)` 先截断 bug 所致)。本期批量新作者头部更极端——`miorin-chan`(48 条)、`meliodasya`(36 条)、`gifts1912`(20 条)、`ambulr`(11 条),但**实测前 8 位批量新作者(共 141 条)全员最高星标 ≤3★**,连续两期证明「首投铺量 ≠ 社区采用」。
3. **标签增速易主**:`安全/权限`(+218)与 `桌面集成`(+214)在 Sync 0009 首次反超 `浏览器自动化`(+188,此前连续三期第一),随后是 `任务/项目管理`(+198)与 `文档/写作输出`(+177)。
4. **0008 补采纠偏**:补采完整 0008 雷达后,`yikart/AiToEarn`(30,448★*)、`Hithink-Tech-Org/Financial-API`(7,151★* / 2,867/月)、`chenkezhen480/dsh-world`(667★ / 25,859/月)、`ECNU/EduWork`(502★)、`LarryE135/dsh-flash-presets`(361★ / 12,846/月)领跑;此前 12-05 误判为「上表即 404」的 `mochi-fish/dsh-fish` 实测存活且高下载(**246★ / 26f / 22,921/月**);`meka-im/google-trends-for-agent`(698★ / 仅 4f)则呈明显异常星/fork 比(174.5:1),未读源码前仅记为 ★ 级异常线索。

## 0009 波雷达新苗子榜(`9dd2d8e54 → edb224dca`,2026-12-19 实测,≥30★ 全 20 仓 Top 16)

> `*` 表示建仓早于 `2026-08-13`(多属跨宿主主项目或早于 DSH 目录的既有仓);其余为 `2026-08-13` 及以后建仓的 DSH 原生新仓。npm 月下载为单源 `api.npmjs.org` 30 天窗口。

| 仓库 | 实测星标 / Fork | 建仓日 | npm 月下载(单源) | 信号判读 / 去向 |
|------|-----------------|--------|------------------|-----------------|
| `tencent-connect/dsh-qqbot` | **688★ / 89f** | 2026-08-14 | **32,025** (`@tencent-connect/dsh-qqbot`) | **0009 原生头号新苗**,官方级 QQ 轨道 + 10 家衍生,[已立 ★★★ 卡](../view_personal_agent/im-personal-hubs/04-dsh-qqbot.md) |
| `oneclickvirt/oneclickvirt` | 391★* / 63f | 2025-09-23 | 1,750 (`dsh-plugin-oneclickvirt`) | 跨宿主虚拟化主仓适配插件 |
| `lili-luo/dsh-plugin-bundle` | **373★ / 45f** | 2026-11-06 | — | 原生多包合集(`model` 观测池,见 [view_model](../view_model/README.md)) |
| `Dataojitori/horon` | 288★* / 30f | 2026-06-25 | 1,879 (`horon-harness`) | 既有仓适配,进入 `view_memory` 观测池 |
| `hermes-labs-ai/lintlang` | 157★* / 23f | 2026-02-28 | — | 语言/静态检查主仓挂 DSH |
| `angel291592/dsh-myintent` | **121★ / 22f** | 2026-09-22 | 315 (`dsh-myintent`) | 原生会话意图控制,进入 `view_session` 观测池 |
| `kanghelyu/dsh-deepseek-flow` | **113★ / 8f** | 2026-08-14 | 857 (`deepseek-flow`) | 原生工作流插件 |
| `theaceteam/aceharness` | 102★* / 0f | 2026-06-11 | — | ⚠ 0 fork 高星比,待观望 |
| `wdcjx/embedded-programming` | 91★ / 9f | 2026-10-18 | — | 垂直嵌入式领域包 |
| `wooooooooood/ai-fiction-writer` | 88★* / 15f | 2026-06-28 | 442 (`ai-fiction-writer`) | 垂直写作包 |
| `hffjjfjfqcxkxjxj-glitch/laowu-pojia` | 74★ / 35f | 2026-12-06 | — | 新仓高 fork 比(非 npm) |
| `littlechenliya/teamlead` | 74★ / 2f | 2026-11-14 | **4,490** (`@xiangyixie/teamlead`) | 多 Agent 团队编排高下载新苗 |
| `regrevia/Oxrail` | 74★ / 0f | 2026-09-04 | **3,093** (`oxrail-dsh`) | 高下载浏览器/代理新苗,入 [view_browser](../view_browser/README.md) 观测池 |
| `beacon-ai-labs/dsh-explore` | 66★ / 1f | 2026-12-15 | **6,653** (`@beacon-ai-labs/dsh-explore`) | 建仓 4 天冲至 6.6k 月下载,待下轮核源 |
| `persistentjzh/dsh-memory-bond` | 45★ / 1f | 2026-12-04 | **2,539** (`dsh-memory-bond`) | 高下载记忆新苗,入 `view_memory` 观测池 |
| `Tencent/workrally-for-dsh` | 33★ / 0f | 2026-12-14 | **3,189** (`dsh-workrally`) | 腾讯官方 org 再投新包 |

## 0008 波雷达补采回填(`8f1a1800e → 9dd2d8e54`,2026-12-19 实测 Top 12)

补齐 0008 轻量重建留下的 1,588 仓盲区(覆盖 1,567/1,588 = 98.7%,≥30★ 共 28 仓):

| 仓库 | 实测星标 / Fork | 建仓日 | npm 月下载(单源) | 状态与纠偏 |
|------|-----------------|--------|------------------|------------|
| `yikart/AiToEarn` | **30,448★* / 5,184f** | 2025-02-24 | — | **已立 ★★★ 卡**([view_tools/integration-bridge/02](../view_tools/integration-bridge/02-aitoearn.md)) |
| `Hithink-Tech-Org/Financial-API` | **7,151★* / 664f** | 2026-06-09 | **2,867** (`@hithink-tech/dsh-finance`) | 同花顺金融 API 既有仓入驻 |
| `meka-im/google-trends-for-agent` | 698★ / **4f** | 2026-11-25 | **7,655** (`google-trends-for-agent`) | ⚠ 星/fork 比 174.5:1 异常高,待核源 |
| `chenkezhen480/dsh-world` | **667★ / 36f** | 2026-10-24 | **25,859** (`dsh-world`) | **已立 ★★★ 卡**([cross-device-agents/04](../view_personal_agent/cross-device-agents/04-dsh-world.md);0008 入库 `agi`) |
| `ECNU/EduWork` | **502★ / 66f** | 2026-09-14 | 817 (`@eduwork/dsh-auto-approval`) | **0009 升格 ★★★ 卡**([replace-shell/03](../view_ui/replace-shell/03-eduwork.md),12 子包教育发行版) |
| `LarryE135/dsh-flash-presets` | **361★ / 19f** | 2026-09-22 | **12,846** (`dsh-flash-presets`) | 高下载原生预设工具,下轮重点候选 |
| `savinglighting/dsh-sd-bridge-guard` | 284★ / 20f | 2026-10-11 | 1,094 (`dsh-sd-bridge-guard`) | 图像桥接守卫 |
| `wm-1688/dsh-workbench` | 261★ / 36f | 2026-11-12 | 1,575 (`dsh-moyu-workbench`) | 社区工作台 |
| `mochi-fish/dsh-fish` | **246★ / 26f** | 2026-10-24 | **22,921** (`@ssamurias/dsh-fish`) | **纠偏**:前文 12-05 误记为 404,实测存活且月下载 2.29 万 |
| `weiwenhao/dudu` | 219★ / 21f | 2026-11-11 | 3,682 (`dsh-dudu`) | 原生新苗 |
| `omnimux-ai/omnimux-client` | **183★ / 9f** | 2026-11-13 | 1,208 (`omnimux-clip`) | **0009 升格 ★★★ 卡**([replace-shell/04](../view_ui/replace-shell/04-omnimux.md),电商视频发行版) |
| `taxueseek/plugin-fast-adapt` | 50★ / 3f | 2026-10-24 | **6,155** (`plugin-fast-adapt`) | 低星高下载适配工具 |

## 新 owner 榜(本期首见、新增 ≥2 条,Top 10 与实时星标反证)

| owner | 新增条目 | 独立仓数 | 主要落点类目 | 实测最高星标 | 形态判读 |
|-------|---------|----------|--------------|--------------|----------|
| `miorin-chan` | **48** | 48 | ui×21, session×8, market×5 | **2★** | `dsh-atlas-*` 等单账号 48 仓连投,高度模板化 |
| `meliodasya` | **36** | 36 | security×13, dev×12, workflow×5 | **0★** | 36 仓全员 0★(`dsh-async-doctor`/`dsh-boundary-fuzzer`…) |
| `gifts1912` | **20** | 20 | tools×6, dev×5, docs×4 | **0★** | 20 仓全员 0★,超长 SEO 关键词仓名 |
| `ambulr` | 11 | 11 | skill×3, dev×2, session×2 | **2★** | `dsh-soda-*` 11 包套件 |
| `changjiang91` | 7 | 5 | agi×2, identity×1, tools×1 | **0★** | `dsh-dfy-*` / `dsh-plugins` |
| `lingda-ai` | 7 | 7 | usage×3, session×1, ui×1 | **0★** | `dsh-plugin-*` 7 包系列 |
| `diewehmut` | 6 | 6 | workflow×3, market×1, notify×1 | **0★** | `dsh-*-curator` 内容采集系列 |
| `hongmaple0820` | 6 | 1 | tools×2, model×1, workflow×1 | **3★** | 单仓 `dsh-plugin-pack` 拆 6 子包 |
| `5alex52` / `maxfantastic` / `shuifa0422` / `sparkjokerben` / `z3377097916-web` | 各 5 | — | 分散多类 | ≤2★ | 多线试水 |

*(全量统计:本期共有 **147 个**新 owner 达到 ≥2 条、**888 个**单条新 owner,合计 **1,035 个**全新 owner。前 8 名铺量新作者合计 141 条却最高仅 3★,说明注册表零门槛与 AI 辅助发包叠加后,"条目数"已彻底与"真实采用"脱钩。)*

## 标签增长(34 组中增量 Top 15)

| 标签 | 上期(0008) → 本期(0009) | 增量 |
|------|------------------------|------|
| 安全/权限 | 1,893 → 2,111 | **+218(本期第一)** |
| 桌面集成 | 1,982 → 2,196 | **+214** |
| 任务/项目管理 | 1,777 → 1,975 | +198 |
| 浏览器自动化 | 1,676 → 1,864 | +188(终结连续三期第一,绝对量仍排第 4) |
| 文档/写作输出 | 1,633 → 1,810 | +177 |
| 上下文/会话工程 | 1,091 → 1,234 | +143 |
| 用量/成本监控 | 1,420 → 1,553 | +133 |
| 主题美化 | 976 → 1,101 | +125 |
| RAG/知识库 | 1,114 → 1,216 | +102 |
| 模型聚合/路由 | 851 → 946 | +95 |
| MCP 协议 | 669 → 747 | +78 |
| 数据/DB | 528 → 603 | +75 |
| 终端/命令行 | 760 → 827 | +67 |
| 视频 | 495 → 550 | +55 |
| Git/DevOps | 446 → 500 | +54 |

**读法与口径提醒**:全表 34 组命中 **12,259/16,390(74.8%)**;标签是描述文本正则命中(注:因 `census.py` 0009 修复英文撇号吞行 bug,上期基数较旧版略有修正,两期均以修后同一解析器重算可比),仅代表「描述里这样写的条目变多」,不等于实测技术采用。另需注意 `安全/权限` 标签的激增部分来自 `data/plugins/*.yml` 事后追加的 HTTP 路由无鉴权披露文本(1,030 / 1,179 条,详见 [FAQ Q03](../../_faq_on_digested/03_unauthenticated-http-routes/answer.md))。
