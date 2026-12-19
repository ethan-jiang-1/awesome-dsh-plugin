# view_proactive_agent — 主动式 agent

> 状态:**已立(前沿专题),7 张源码级单卡(全部 ★★★)**。数据截止 `main@edb224dca`(Sync 0009,2026-12-19,16,390 条);上游原型 `deepseek-ai/dsh-superagent-prototype@8c32a9dc`(**25,612★ / 3,266 forks**,2026-12-19 实时值)。注册表全量 `grep -rilE 'super[-_]?agent' data/plugins` 命中 **20** 条(`delta.py` ③b:`15 同名 + 5 描述 = 20`),已完成分层(**11 真依赖 + 6 设计衍生 + 3 同名无关**);前期 0007 基线深读见 [`_faq_on_digested/02_superagent-dependents/`](../../_faq_on_digested/02_superagent-dependents/question.md)。

## 读者与价值

- **谁该读**:团队 lead / 平台工程师,在评估"要不要让 agent 接真实工作(代码仓或业务系统)";以及写 `SourceKind`、看板、可观测插件的作者。
- **解决什么**:派活靠人转述、长任务看不见、agent 主动起来又怕失控;现有 CI/机器人只能规则触发,不能"读懂请求→准入裁定→开工作项→隔离执行→回原对话/业务对象"。
- **适用面**:单仓/单团队或已接 Bridge v1 的内部业务系统、有明确来源(GitHub/飞书/微信/钉钉/业务事件/本地会话)、能接受 worker 以 OS 用户执行;不适合多仓、强合规、要求开箱即用的组织。
- **业务价值**:少一次人工转述、每条工单可追踪、授权可审计、执行可隔离;代价是要维护分叉/契约与宿主版本。**星标不是采用**,安装量、issue、外部契约被复用才是。
- **读法**:每张卡先看前三节(问题/适用面/价值),再看一屏事实与技术细节。

![view_proactive_agent 插件图谱](plugin-map.svg)

## 为什么单独一册

不是因为它条目多——20 个候选命中、11 个真依赖、6 个设计衍生,体量远低于五领域(最小 `memory` 667 条)。是因为**读者问题不同**:

- 五领域问"这个插件是什么、怎么接、值不值得装";
- 这里问"**谁能让 agent 自己开始干活、凭什么、在哪执行、干完回哪里**"。

这个问题横跨 workflow(编排)、session(会话)、remote(渠道)、dev(可观测)、ui(面板)、tools(监督层)。放在 `view_workflow` 下会把 session/remote/dev/tools 的成员硬塞进 workflow;单独成册才能按**依赖层**组织,而不是按官方类目。

## 定义(三条同时成立)

1. 有**外部输入源**(GitHub / 飞书 / 微信 / 钉钉 / Bridge v1 业务系统 / 本地会话),不是只由当前会话手动派活;
2. 有**准入/裁定**环节(名单、规则、accept mode、Mandate),不是每条消息都执行;
3. 接受后生成**可追踪的工作项**(Ticket/工单),在**独立会话或目录**里执行,结果**回到原对话或业务对象**。

与相邻概念的分界:

| 容易混的 | 不是本册 | 区别 |
|----------|----------|------|
| multi-agent | 团队协作 | 那边问"多个 agent 怎么分工";这里问"谁让 agent 开始、凭什么" |
| external-engine | 挂外部引擎 | 那边把活交给外部引擎;这里引擎仍是 DSH,变的是入口与授权 |
| session 自动化 | 定时/唤醒 | 那边是"什么时候叫醒会话";这里是"外部请求如何变成受权工作项" |
| 个人 Agent | 24/7 生活助手 | [view_personal_agent](../view_personal_agent/README.md) 以"人"与出站防越权为中心;本册以"工单"与入站准入为中心 |
| 桌宠/陪伴 | 人格化交互 | 那边是"像谁";这里是"能替谁做什么、做到哪一步" |

## 成员与卡

上游根:`deepseek-ai/dsh-superagent`(仓库现名 `...-prototype`)——不在注册表,`private: true` 不发 npm;它定义 Source / Policy / Ticket / Mandate / Assignment / Subscription 的语义。

| 子分类 | 定义 | 注册表成员 | 已立卡 |
|--------|------|-----------:|-------:|
| [runtime-forks](runtime-forks/README.md) | 整树分叉或 vendor 上游内核 | 7 | 4 |
| [contract-extensions](contract-extensions/README.md) | 吃 `stateDir`/`orchestrator.sqlite`/`SourceKind`/profile 契约 | 4 | 2 |
| [design-derivatives](design-derivatives/README.md) | 以领域模型为起点另写实现 | 6 | 1 |

### 七张卡(全部 ★★★)

| 卡 | 层 | 一句话 | 实时声量(2026-12-19) |
|----|----|--------|---------------------:|
| [runtime-forks/01-hiseax](runtime-forks/01-hiseax.md) | D1 | 92/92 上游源文件全在且全改;把部署面重写成 Windows + 微信 + 看板 | **143★** / npm — |
| [runtime-forks/02-local](runtime-forks/02-local.md) | D1 | 入口从"GitHub 仓库"换成"坐在这台机器前的人",代价是整树同名 | **12★** / npm — |
| [runtime-forks/03-nelson](runtime-forks/03-nelson.md) | D1 | 只 vendor 2,088 行纯内核,把 A2A 的签名与结算套在外面 | **11★** / npm **9,832/月** |
| [runtime-forks/04-desktop](runtime-forks/04-desktop.md) | D1 | 2★ 的薄分叉,把 super-agent 装进你正开着的那个 profile | **2★** / npm **1,138/月** |
| [contract-extensions/01-trace](contract-extensions/01-trace.md) | D2 | 只读一张库,把 Super-agent 的黑箱摊成泳道图 | **0★** / npm **787/月** |
| [contract-extensions/02-biz-ai-bridge-source](contract-extensions/02-biz-ai-bridge-source.md) | D2 | 零 import 上游接进 `SourceKind`,让 Bridge v1 业务事件以待审提案唤醒 agent | **3★**(主仓) / npm **429/月** |
| [design-derivatives/01-mycf711](design-derivatives/01-mycf711.md) | D3 | 留住管线,换掉记账单位:默认 `inline` 把 super-agent 缩成一次唤醒 | **60★** / npm **36,514/月** |

未立卡成员(10 个):

- **D1(3 个)**:`439436269-ctrl/dsh-superagent`(多仓 + IM 桥)、`DASHAN-0079/dsh-superagent-adapt`(0.2.2-rc.3 适配)、`chenkai2/dsh-superagent-dingtalk`(0008 新增,`@5a82b88c`, `@chenkai114/dsh-superagent-dingtalk@0.0.50`, npm **9,652/月**:源码核验为完整上游运行时分叉,保留 `github-watch`/`feishu-watch` 并新增 `dingtalk-watch`,**非**薄 D2 插件);
- **D2(2 个)**:`luckyxiang6688/dsh-superagent-wechat-source`、`MingoYung/dsh-superagent-power`;
- **D3(5 个)**:`NattoCB/dsh-plugin-superagent`、`shilaoban666/dsh-imperial-court`、`BioAIEvolu/dsh-superagent-ptc`(0008 新增,`@ddd44f4c`, 4★)、`geyonder/dsh-superagent-fleet#package`(0008 新增,`@c661e71b`, 5★)、`Jon-Gaara/dsh-agent-orchestrator`(0009 新增,0★)。

> 另 3 个仅同名无关条目(D0,不入本册):`Yukikaze-Ai/dsh-ladder-superagents`、`superagents-lab/dsh-s1`、`wychmod/dsh-mini-superagent#dsh-mini-superagent`(原 0007 第 4 个无关项 `LittleChenLiya/dsh-superagent` 已于 Sync 0009 从注册表移除)。

## 快照与影响力

- 注册表 20 个 `super[-_]?agent` 命中:**11 个真依赖**(7 D1 + 4 D2)、**6 个设计衍生**(D3)、**3 个仅同名无关**(D0);本册收 **17** 个注册表成员。
- 上游 **25,612★ / 3,266 forks**(2026-12-19 实测),但 `private: true`、不发 npm,且停在 `2026-10-31`(`@8c32a9dc`);它是这册所有线的语义来源,不是可安装的依赖。
- 依赖者里仍只有 **HiSeax 143★** 过百星;第二是 D3 的 **MYCF711 60★**(不是依赖),再往下 local 12★、nelson 11★、fleet 5★、ptc 4★、biz-ai 主仓 3★、desktop 2★。
- **星标不是唯一量纲(2026-12-19 实时快照)**:MYCF711 60★ 但 npm 月下载 **36,514**;nelson 11★ 月下载 **9,832**;chenkai2 钉钉分叉 0★ 但 npm 月下载 **9,652**;desktop 2★ 月下载 **1,138**;trace 0★ 月下载 **787**;biz-ai-bridge-source 主仓 3★ 月下载 **429**;而 143★ 的 HiSeax 仍只能 clone/`link:` 装。
- 这册没有"千星社区锚";它的影响力是**定义一个品类**——上游把 Source/Policy/Ticket 写成可讨论的模型,下游正在从"整树分叉补部署面"向"消费 `SourceKind` 契约 + 借语义重写"分化。

## 稳定性判读

**有供给、持续分叉,且在 Sync 0008/0009 首次出现外部 `SourceKind` 契约复用信号。** 七张卡与 0008/0009 新增源码核验后,收敛出四条判断:

- **D1 分叉仍在加码,且容易从自述误判为薄插件**:HiSeax=Windows+微信+看板,local=本机工作区,desktop=现有 profile,nelson=A2A,ctrl439=多仓+IM,adapt=宿主版本,0008 新增的 `chenkai2/dsh-superagent-dingtalk` 虽自述像钉钉 Source,源码却是完整 133 文件运行时分叉(把 `dingtalk-watch` 并列挂进 `github-watch`/`feishu-watch`)。它们复用的是同一套领域模型,不是同一个可装插件接口。
- **D2 首次走出"只读单人实验",出现真实外部 `SourceKind` 契约复用**:`ITC-cloud-soft/biz-ai#superagent-source` 零 import `dsh-superagent`,在运行时等待 `ctx.orchestrator` 注册 `bridge` Source 并把业务系统事件转成待审提案,使第三方 D2 `Source` 插件由 1 翻倍到 2(D2 总数 3→4),证明上游 `docs/008-cookbook.md` 的扩展点能被外部团队脱离源码落地。但契约依旧**没有版本号**:`trace` 读 `orchestrator.sqlite` 6 表 + 3 kv 族,`biz-ai-bridge-source` 鸭子类型匹配 zod schema 并复刻 `key()` 哈希,上游改形状仍会运行期静默失效。
- **D3 加速分化,验证语义可脱离实现落地**:除 `MYCF711`(默认 `inline` 会话唤醒)外,0008/0009 连续冒出 `BioAIEvolu/dsh-superagent-ptc`(借 Mandate + 独立 Reviewer 叠在原生 PTC/Teams)、`geyonder/dsh-superagent-fleet`(多仓库待拍板总控台)与 `Jon-Gaara/dsh-agent-orchestrator`(结构性工具隔离 Router/Worker)。共同收敛点仍是**人保留验收/拍板权**。
- **距离"标准成形"还差两步**:一是上游仍停在 `private: true` 的研究原型(无 npm 包与带版本号的 SDK 类型);二是尚未出现多个第三方共同读写同一份公开协议/schema。

## 与五领域的关系

| 册 | 关系 |
|----|------|
| [view_workflow](../view_workflow/README.md) | 本册从它的 `proactive-agent` 候选升级而来;workflow 只留一句指针 |
| [view_personal_agent](../view_personal_agent/README.md) | 兄弟前沿专题:那边管"24/7 个人数字代理人与出站防越权",本册管"外部来信入站授权与工单派活",严格不混收 |
| [view_session](../view_session/README.md) | MYCF711 的"会话级唤醒"与 `fleet` 多仓库控制台是 D3 成员;session 册负责会话生命周期,不重复本册的授权分析 |
| [view_tools](../view_tools/README.md) | 渠道/桥接类工具若只做渠道不建工单,仍归 tools |
| `view_remote`(未立) | 微信/飞书/钉钉渠道目前寄在本册;remote 立册后再交叉登记 |

## 数据与复现

```sh
grep -rilE 'super[-_]?agent' data/plugins | wc -l                      # 20
git ls-remote https://github.com/deepseek-ai/dsh-superagent HEAD       # 8c32a9dc…
python3 _digested/ecosystem/census.py                                  # 16390 条
python3 _digested/ecosystem/view_data.py                               # cards.json / health.md
```

星标、forks 与 npm 月下载为 2026-12-19 实时快照(`live-2026-12-19.json` / `radar-*-2026-12-19.json` 与当日 API 复核);注册表计数来自 `main@edb224dca`。卡内 `repo@commit` 是读源码时的 HEAD。
