# `_view` — 生态动向呈现层(可再生视图)

> **这是什么**:对外的生态动向与干货入口。回答外部读者的四个问题——①什么冒出来了、②哪里热闹、③热闹领域里谁说了算、④**有哪些干货可直接借鉴**。结构数字由 `census.py`/`delta.py` 复现,卡片级与新苗子实时指标由 `_snapshots/` 归档,每轮 upstream 同步后覆盖式重建前三块板,`04-leverage.md` 按新机制增量更新。

**数据截止**:`main@edb224dca`(2026-12-19,Sync 0009,**16,390 条 / 15,788 唯一仓**);本期区间 `9dd2d8e54`(2026-12-04,14,730 条)→ `edb224dca`(2026-12-19,16,390 条,15 天净 `+1,660` 条 / `+1,614` 仓)。三层实时探针已于 `2026-12-19` 全量刷新([`live-2026-12-19.json`](../ecosystem/_snapshots/live-2026-12-19.json)、[`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`](../ecosystem/_snapshots/radar-9dd2d8e54-to-edb224dca-2026-12-19.json) 99.8%、补采 [`radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json`](../ecosystem/_snapshots/radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json) 98.7%、[`stars-2026-12-19.json`](../ecosystem/_snapshots/stars-2026-12-19.json) 99.1%),实时卡片健康见 [`_data/health.md`](../_data/health.md)。
**写作规范**:卡片与领域册的读者顺序、适用面/价值要求、反模式与卡图规范见 [`WRITING.md`](WRITING.md)。
**复现**:`python3 _digested/ecosystem/census.py`(全量)+ `python3 _digested/ecosystem/delta.py 9dd2d8e54 edb224dca`(本期 diff)+ `python3 _digested/ecosystem/live_probe.py --asof 2026-12-19` + `python3 _digested/ecosystem/radar_probe.py --delta 9dd2d8e54 edb224dca --asof 2026-12-19` + `python3 _digested/ecosystem/view_data.py` + `python3 _digested/_view/svggen.py`。
**⚠ 数据边界**:仓库提交边车 `data/stars.json` / `data/downloads.json` 仍基本停留在 2026-08-19(含极少数单条 09-04/11-02/08-25);趋势、新苗子与头部排名统一以 `_snapshots/` 带日期实时采样为准。注意卡片与雷达的 npm 月下载来自单源 `api.npmjs.org`,与 0009 上游站点 `npmjs.org + npmmirror` 双源合并口径不同。

## 四块板

| 板 | 回答 | 文件 |
|----|------|------|
| ① 冒出来的 | 新 owner 群体(含批量形态核验)、0009 与 0008 双波实测高星新苗子、标签增长 | [01-emerging.md](01-emerging.md) |
| ② 哪里热闹 | 23 类热度排名(严格按新增降序、含改类净值)、真/假热闹判别 | [02-heat-map.md](02-heat-map.md) |
| ③ 锚 | 热闹领域的有影响力之物(扩散 × 声量 + 全 23 类 2026-12-19 实时 Top 3) | [03-anchors.md](03-anchors.md) |
| ④ 干货借鉴 | 不用回原 repo 翻:可抄走的架构模式、反模式与 `_leverage/` 四册总路由 | [04-leverage.md](04-leverage.md) |

## 领域专册(`_digested/view_<领域>/`,共 9 册 74 卡)

对**已经稳定且有突出条目**的领域单独立册,每个领域是 `_digested/` 下一级子目录、入口 `README.md`,其下再分子分类与单卡。**立册门槛是默认值,不是硬规定**:数值见 [`../AGENTS.md`](../AGENTS.md) §二,生态涨了可以抬,某个领域突然热了可以破例先立。截至 Sync 0009,全部 9 册共 **74 张单卡(71 张 ★★★ 源码卡 + 3 张 ★★ 开源标杆参考卡)**,均已补齐标准 11 节与同名源码架构图。

| 专册 | 类型 | 领域 | 状态 |
|------|------|------|------|
| [view_ui](../view_ui/README.md) | 类目大册 | 界面与交互(`ui` 3,274) | 已立(13 卡,全部 ★★★;0009 升格 EduWork/omnimux + 新增 `dsh-context`) |
| [view_tools](../view_tools/README.md) | 类目大册 | 工具箱(`tools` 2,408) | 已立(10 卡,全部 ★★★;0009 新增 `dsh-market`、`dsh-ops`) |
| [view_session](../view_session/README.md) | 类目大册 | 会话管理(`session` 1,293) | 已立(8 卡,全部 ★★★;0009 新增 `dsh-infinite-gen-5`) |
| [view_workflow](../view_workflow/README.md) | 类目大册 | 工作流(`workflow` 1,074) | 已立(8 卡,全部 ★★★) |
| [view_model](../view_model/README.md) | 类目大册 | 模型接入与路由(`model` 829) | **0009 新立**(3 卡,全部 ★★★:`dsh-our-free-model`、`dsh-connect-workbuddy`、`dsh-model-router`) |
| [view_memory](../view_memory/README.md) | 类目大册 | 记忆与知识库(`memory` 667) | 已立(8 卡,全部 ★★★;0009 `OpenViking` 升格 ★★★) |
| [view_browser](../view_browser/README.md) | 跨域专题 | 浏览器操控与联网检索(`browser` 297 + 跨类 1,864) | **0009 新立·跨域专题**(3 卡,全部 ★★★:`BrowserSkill`、`omdsh-dev/dsh-browser`、`dsh-free-search`) |
| [view_proactive_agent](../view_proactive_agent/README.md) | 跨域专题 | 主动式 Agent(Superagent 生态) | **已立·前沿专题**(7 卡,全部 ★★★;0009 新增外部真 D2 扩展 `biz-ai#superagent-source`) |
| [view_personal_agent](../view_personal_agent/README.md) | 跨域专题 | 个人 Agent(Muse / Dots / Grok Bot / IM 枢纽) | **已立·前沿专题**(14 卡:**11 张 DSH ★★★** [6 未入库 + 5 已入库,0009 新增 `dsh-im` / `dsh-qqbot`] + **3 张外部 ★★ 参考卡**) |

### 候补专题(未立册)

不是领域册,只是"可能长成专题"的观察项;每轮同步后重估,达标才立。原候补的 `model` 与 `browser` 已于 Sync 0009 正式立册。

| 候选 | 证据(0009 基线 `edb224dca`) | 判断 |
|------|------------------------------|------|
| **dev** | 886 条(+101),头部 `dsh-routing-suite`(6,991★)、`mirage`(4,062★*)、`oh-my-agent`(1,519★*) | 仍候补:待对 `dsh-routing-suite` 做源码级复核并判断是否能划清与 `workflow` / `tools` 的边界 |
| **usage** | 854 条(+89),头号锚 `bowenliang123/dsh-context`(5,659★)已入 [view_ui/enhance-shell/07](../view_ui/enhance-shell/07-dsh-context.md) | 仍候补:单锚结构显著(次席 862★),暂不单独立册 |
| **docs / vision / security** | `docs` 341(宿主办 `archify` 112k★* + `univer-office` 813★);`vision` 277(`modlens` 5,201★*);`security` 425(`cc-safety-net` 2,260★*、`helm-d` 2,001★) | 仍候补:安全深挖已落在 [`_leverage/leverage/lever-draw-limit`](../../_leverage/leverage/lever-draw-limit/README.md),其余视后续原生锚成熟度评估 |

**册内结构(三级)**:领域册 `README.md` 是入口(状态 + 读者与价值 + 卡表 + 稳定性判读)→ 子分类 `<子分类>/README.md`(定义 + 成员 + 立卡条件)→ 单卡 `<子分类>/NN-<slug>.md`(标准 11 节 + 同名源码架构图)。子分类从头部条目的真实机制归纳,分型会随生态重划;单卡编号在每个子分类内从 01 起。

每个领域册顶部另有一张 `plugin-map.svg`:由 [`svggen.py`](svggen.py) 从单卡 frontmatter + live/stars 快照自动生成三层布局(深色头部 + Top 3 锚行 + 子分类双列泳道),点击卡片可打开对应 MD。图谱的证据级必须与卡片 frontmatter 一致(`verify.mjs` 强制校验)。

## 纪律

- **视图零原创**:`_view/` 汇总板与领域册 README 的结构数字必须可由 `census.py`/`delta.py` 复现,实时值必须能对到最新 `_snapshots/live-*.json` 或增量雷达快照,机制与借鉴结论必须指向 `view_*` 源码级单卡、`_leverage/` 或 `_digested/mechanics/`;而 `view_*` 下的 ★★★ 源码卡本身就是第一手源码证据源(锁 `repo@commit` 与文件行号)。
- **候选 ≠ 采纳**:扩散数先按 `delta.py` ③b 的同名/描述分层,再由卡片逐条判定;不得把同名碰撞(如 `dsh-browser-*`、`dsh-context-*`)写成"协议接入数",也不得把"零协议复用"写成"零提及"。
- **覆盖式重建**:每轮同步后本目录前三块板(01/02/03)整页重写,不追加历史;历史在 `_change_log/` 与 ecosystem 档案里。
- **一屏契约**:读者只读各页顶部一屏,即可得到该板答案与数据新鲜度。
