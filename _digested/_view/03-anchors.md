# ③ anchors — 锚候选与明星

> **本期区间**:`8f1a1800e`(2026-11-25,13136 条)→ `9dd2d8e54`(2026-12-04,14730 条)。
> **实时声量快照**:仍为 **2026-11-27 三层实采**(`stars-2026-11-27.json`,12,501/12,636 唯一仓 = 98.9%;`live-2026-11-27.json`,46/46 卡;`radar-29b3ed46e-to-8f1a1800e-2026-11-27.json`,99.4%)——**0008 新增 1636 仓声量未采**,下表头部与两轴声量均不含 0008 波。旧的 2026-08-19 冻结边车仅保留作历史对照。
> **复现**:`python3 _digested/ecosystem/delta.py 8f1a1800e 9dd2d8e54`(③b 候选分层,已跑)+ `python3 _digested/ecosystem/radar_probe.py --delta 8f1a1800e 9dd2d8e54 --asof <date>`(未跑)+ `python3 _digested/ecosystem/live_probe.py --asof <date>`(未跑)。口径见 [`_method/02`](../_method/02-anchor-metrics.md),证据等级见 [`../AGENTS.md`](../AGENTS.md) §一 底线 3。

## 两轴:声量 × 扩散(锚候选 / 明星)

星标是**声量**(且易受主项目背书或病毒传播稀释),第三方提及/衍生是**扩散**(每期名单现算)。两轴都高才是真锚;只有声量高的是"明星";想直接抄走经过源码验证的机制见 [④ leverage](04-leverage.md)。扩散列的原始候选数已按 0008 ③b 重算;**卡内判定(真依赖数)未重跑**,仍为 0007 口径。

| 对象 | 实时声量(2026-11-27) | 扩散(0008 ③b 原始候选 → 卡内判定) | 判定 | 单卡 |
|----|--------|------|------|------|
| `DSH-better-sidebar` | **5,357★** / 382,551 月下载 | **69 候选**(1 同名 fork + 68 描述;0007 为 66,新增 `dsh-md-annotator`/`dsh-sidebar-git-graph`/`dsh-ark9canvas` 等)→ 卡内判定维持 0007 口径 | **平台候选**:右栏原生 Tab 注册表 | [enhance-shell/01](../view_ui/enhance-shell/01-better-sidebar.md) ★★★ |
| `hindsight` | 63,745★\* / 147,875 月下载 | **14 候选**(11 同名 + 3 描述;同名壳激增:`hindsight-control-plane`/`hindsight-local-optimize`/`hindsight-gui`)→ 卡内判定 **4 个**真记忆工具(0007 口径,未重验) | **标准候选**:收敛在服务端 API + `~/.hindsight` 配置 + bank 命名 | [host-backed/01](../view_memory/host-backed/01-hindsight.md) ★★★ |
| `dsh-superagent`(上游) | 24,565★\*(不在注册表) | **19 候选**(16 同名 + 3 描述;0008 新增同名 ≥4:`dsh-superagent-ptc`/`dsh-superagent-adapt`/`439436269-ctrl/dsh-superagent`/`superagents-lab/dsh-s1`,待验真依赖)→ 卡内判定 **9 个真依赖**(0007 口径) | **品类定义者**:定义了 Source/Policy/Ticket 语义 | [view_proactive_agent](../view_proactive_agent/README.md) ★★★(6 卡) |
| `dsh-agent-teams` | **3,112★** / 62,898 月下载 | 3 候选(`ChenXu233/dsh-agent-teams` 同名、`dadgrand/dsh-agent-teams-dashboard`、`dsh-team-v3` 描述)→ 卡内判定 **6 条真衍生/硬依赖**(0007 口径) | **workflow 最接近锚**:纯 DSH 原生,收敛在 `team.json` 与 patch 行 id | [multi-agent/01](../view_workflow/multi-agent/01-agent-teams.md) ★★★ |
| `dsh-genui` | **1,067★** / 67,561 月下载 | **30 候选**(4 同名 + 26 描述;0007 为 26,新增 `dsh-genui-a2a`/`dsh-genui-scope`/`lhuans/dsh-genui` 同名)→ 卡内判定 3 依赖/伴生 + 3 同类 + 4 互操作(0007 口径) | **协议栈候选**:声明式 JSON + 按需 Skill + 四表面渲染 | [inline-genui/01](../view_ui/inline-genui/01-genui.md) ★★★ |
| `dsh-TUI` | **8,333★** / 80,099 月下载 | 9 候选(**5 同名** + 4 描述;同名新增 `dsh-tui-pi`/`dsh-tui-app`/`dsh-tui-pro`)→ 卡内判定 2 条真对接(0007 口径) | **声量锚 / 扩散苗子** | [replace-shell/01](../view_ui/replace-shell/01-dsh-tui.md) ★★★ |
| `billion-context` | 8,555★\* / 3,873,165 月下载 | 10 候选(2 同名 + 8 描述;新增 `billion-context-patched`/`billion-context-dsh` 同名分叉) | **代理层高声量**:星标属主项目 | [compression/01](../view_session/compression/01-billion-context.md) ★★★ |
| `OpenViking` | 42,892★\* / 48,817 月下载 | 4 候选(3 同名 + 1 描述;新增 `dsh-openviking-enhance`/`dsh-openviking-manager`) | **对接基线,未成标准** | [host-backed/02](../view_memory/host-backed/02-openviking.md) ★★ |
| `modlens` | 5,096★\* | 4 候选(描述;新增 media-lens/quicksight/visionforge) | vision 参考实现,未逐条源码判定 | — ★ |
| `treg` | 9,642★\* / —(未发 npm) | 3 候选(全为 `RestRegular` 子串假阳性)→ 真实扩散 **0** | **明星,非锚** | [single-purpose/01](../view_tools/single-purpose/01-treg.md) ★★★ |
| `ouroboros` | 6,388★\* / —(未发 npm) | **0** | **明星,非锚** | [external-engine/01](../view_workflow/external-engine/01-ouroboros.md) ★★★ |
| `AiToEarn`(主仓) | **29,096★**(2026-12-05 实测)/ 4,985f | 0(0008 ③b 无候选) | **明星,已立卡**:OAuth 自管理 MCP 桥 + 13 技能包,0008 轮 packages/→skills/ 形态迁移;29k★ 属主项目非 DSH 面 | [integration-bridge/02](../view_tools/integration-bridge/02-aitoearn.md) ★★★ |
| `dsh-mnemon`(观察) | 1,139★(11-27) | **7 描述候选**(0008 新进模仿榜:`dsh-experience-recall`/`dsh-llm-wiki`/`dsh-home-sync` 等) | **扩散苗子**:描述级模仿首次成簇,待卡内判定 | [view_memory](../view_memory/README.md)(册内) |
| `dsh-engramory`(观察) | 160★(08-19 边车) | 1 同名候选(`yffo/dsh-engramory-recall`) | 扩散苗子,单点 | — |

*(\* = 仓库级高星属于跨宿主主项目或早于 DSH 的宿主仓,不代表 DSH 适配层独立热度。)*

## 一屏答案

1. **扩散轴真锚未变**:真正形成第三方生态的仍是 `better-sidebar`(69 候选,稳步涨)、`dsh-superagent`(9 真依赖 + 4 新同名待验)、`hindsight`(4 真记忆工具,但同名壳激增至 11)、`dsh-agent-teams`(6 真衍生)与 `dsh-genui`(30 候选);`ouroboros`/`treg` 扩散仍为零,明星而非锚。
2. **0008 模仿信号全面上涨但判定欠账**:better-sidebar 66→69、genui 26→30、hindsight 同名 7→11、dsh-TUI 同名 2→5,且 `dsh-mnemon` 首次以 7 个描述候选进入模仿榜——**本轮只重算了原始候选,卡内逐条判定未重跑**,下轮雷达补采时应一并做。
3. **0008 补充实测产出三张新卡(2026-12-05)**:`AiToEarn` 29,096★ 明星入卡(★★★,内容变现桥)、`EduWork`/`OmniMux` 以发行版新形态入 replace-shell(★★)——都走的是「定向 gh api 实测 + 源码/README 分级取证」,而非等雷达。0008 新增其余 1636 仓仍是声量盲区。
4. **0007 波新苗子仍是最近一次实测**(11-27 快照):`dsh-workflow-lite` 308★ 等,详见 [01-emerging](01-emerging.md)。

## 全 23 类实时头部总览(仍为 2026-11-27 全库 12,501/12,636 仓实采;0008 新增不在内)

> `*` 标注仓库创建于 `2026-08-13` 之前(大概率属宿主主项目或早于目录的 monorepo 背书);其余为 `2026-08-13` 及以后建仓的 DSH 生态项目。仅列每类按唯一仓库去重后的 Top 3,未读源码项均为 ★ 级信号。

| 类目 | 实时星标头部 Top 3(2026-11-27) | 判读与领域册 |
|------|----------------------------------|--------------|
| `ui` | `zhu1090093659/dsh-web#packages/dsh-web-all` 10,660\* · `ccch1mneyyy/dsh-TUI` 8,333 · `MeteorNOX/DeepSeek-Balance-Whale-Widget` 7,485(另 `better-sidebar` 5,357\* 为扩散第一) | 最成熟盘子;见 [view_ui](../view_ui/README.md) |
| `tools` | `Tencent/WeKnora#dsh-weknora` 38,327\* · `DayuanJiang/next-ai-draw-io#dsh-plugin` 37,204\* · `superdesigndev/treg` 9,645\*(原生第一 `T-Auto/dsh-ops` 6,032) | 头部仍被跨宿主主项目占据;见 [view_tools](../view_tools/README.md) |
| `session` | `ranxianglei/billion-context` 8,556\* · `Minglink/dsh-infinite-gen-4` 4,778 · `liangmianya/dsh-synapse` 781 | 标准协议仍未收敛;见 [view_session](../view_session/README.md) |
| `workflow` | `loopx-project/loopx#dsh-loopx-plugin` 6,767\* · `Q00/ouroboros#integrations/dsh-plugin` 6,388\* · `chuspeeism/dashi-taskboard#deepseek-harness` 3,539\*(原生第一 `dsh-agent-teams` 3,112) | 本期占比 +0.3pp 唯一明确加速;见 [view_workflow](../view_workflow/README.md) |
| `memory` | `vectorize-io/hindsight#coding-agents` 63,745\* · `volcengine/OpenViking#examples/dsh-memory-plugin` 42,893\* · `MemTensor/MemOS#memos-local-plugin` 12,521\*(原生第一 `dsh-mnemon` 1,139) | 三大机构背书领跑;`mnemon` 本期进模仿榜,见 [view_memory](../view_memory/README.md) |
| `model` | `Ebony-Vinyl/dsh-our-free-model` **88,499** · `dingminhua/dsh-connect-workbuddy` 2,056 · `Alice-Marx/dsh-model-router` 1,021 | 免费模型车道仍是全库最高原生星标;本期 maburykh-gif 同构网关包×9 涌入 |
| `dev` | `yjh051108/dsh-routing-suite` 7,027 · `strukto-ai/mirage#dsh` 3,939\* · `first-fluke/oh-my-agent#dsh` 1,479\* | 立册观察线延续 |
| `usage` | `bowenliang123/dsh-context` 5,546 · `Han-1413141/dsh-cost-meter` 760 · `wssfk12138/dsh-damage-pulse` 291 | 本期 skyrocks 配额工具群×11 涌入 |
| `market` | `dsh-market/dsh-market` 13,611 · `zhu1090093659/dsh-web#packages/dsh-plugin-manager` 10,660\* · `LivXue/dsh-plugin-shop#dsh-plugin-shop` 665 | 分发轨道本身是超级流量入口 |
| `identity` | `kingcharleslzy-ai/dsh-purge` 12,995 · `aureth-labs/dsh-aurabot-qq` 749 · `ECNU/EduWork#dsh-oidc` 424 | 社区分支拉高类目声量 |
| `skill` | `tw93/Mole#mole` 76,368\* · `zhu1090093659/dsh-web#packages/dsh-skill-explorer` 10,660\* · `QingYunA/answer-me-with-html` 6,692 | 原生 HTML 输出技能 6.7k★ 待核验 |
| `theme` | `elysia395/dsh-wallpaper-engine` 8,260 · `Small-tailqwq/dsh-deep-whale#maid-atelier` 3,153 · `Nwflower/dsh-claude-style` 725 | 高星低衍生形态 |
| `fun` | `PC2005-cloud/dsh-pet#dsh-pet` 6,772 · `flizzywine/dsh-tavern#dsh-tavern` 1,779 · `Alterssss/dsh-bili-whale` 1,137 | **注意**:本期 jj55582498-ship-it fun×21 刷屏,类目水分待抽样 |
| `notify` | `xmanrui/dsh-im` 3,834 · `shaobeichen/dsh-pocket` 3,187 · `c1overzz/dsh-bili-scroll` 1,479 | IM 通道稳定双三千星 |
| `remote` | `zhu1090093659/dsh-web#packages/dsh-ssh` 10,660\* · `liguobao/ds-harness-remote` 3,854 · `saya-ch/dsh-mobile` 1,011 | 三强格局延续 |
| `browser` | `Tencent/BrowserSkill#dsh-plugin-browserskill` 10,766\* · `DDDMUC/dsh-free-search` 1,741 · `omdsh-dev/dsh-browser#packages/browser/bridge-browser` 1,148\* | 标签连续三期增速第一,单独立册评估升级为"应尽快" |
| `docs` | `tt-a1i/archify#integrations/deepseek-harness` 100,694\* · `dream-num/dsh-univer-office` 763 · `ECNU/EduWork#dsh-knowledge-studio` 424 | 十万星级宿主背书 |
| `vision` | `liustack/modlens` 5,096\* · `ysr666/dsh-vision-router` 1,306 · `Anionex/dsh-vision-toolkit` 951 | 头部均破千星 |
| `security` | `kenryu42/cc-safety-net` 2,109\* · `ADWMC/helm-d#helmd` 1,539 · `toby-bridges/api-relay-audit` 934\* | 见 [`_leverage/leverage/lever-draw-limit`](../../_leverage/leverage/lever-draw-limit/README.md) |
| `git` | `zhu1090093659/dsh-web#packages/dsh-git-graph` 10,660\* · `Akimiya-z/codex-guard#dsh` 131 · `xbzbing/dsh-git-panel` 62 | 除 dsh-web 子包外普遍长尾 |
| `agi` | `FuRongJun-1999/dsh-memory` 757 · `Clearailhc/clearai-dsh` 700 · `oriliz/agent-crop` 332 | 小盘探索 |
| `voice` | `Yuuyuko-uu/dsh-tts-bridge` 270 · `Fishsb/dsh-voice-prompt-enhancer` 135 · `PolinniZhong/dsh-omi-voice` 75 | 小盘,本期 +30 条略快 |
| `wsl` | `6Mikao9/dsh-wsl-workspace` 125 · `XINY11451/dsh-wsl` 21 · `stallenlu/dsh-wsl-suite` 4 | 零增长小类 |

*(异常星/fork 比提醒:个别高星原生仓星/fork 比值极高(如 2,674★/12 forks);未经源码与下载交叉核验前,所有未立卡高星条目只视为 ★ 级线索。)*

## 本期缺口(下轮优先)

1. **0008 波雷达补采(第一优先)**:1636 个新增仓零声量数据,"新增头部"全空是采集缺口;补采后回填 ① 板新苗子榜与本表。
2. **模仿信号卡内判定**:better-sidebar +3、genui 同名×3、hindsight 同名壳×3、dsh-TUI 同名×3、superagent 同名×4、mnemon 描述×7 全部停在原始候选,未逐条验真依赖。
3. **fun 类目水分抽样**:`jj55582498-ship-it` 单账号 21 条,是检验"模板化批量投稿"的最佳样本。
4. **千星级原生仓立卡欠账延续**:`dsh-our-free-model`(88k★)、`dsh-routing-suite`(7k★)、`T-Auto/dsh-ops`(6k★)、`dsh-context`(5.5k★)、`answer-me-with-html`(6.7k★)仍无 ★★★ 卡;OpenViking 仍 ★★。
