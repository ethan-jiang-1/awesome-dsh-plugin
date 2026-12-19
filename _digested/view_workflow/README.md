# view_workflow — 工作流

> 状态:**已立册,8 张单卡(全部 ★★★ 源码级)**。`1,074` 条(占全量 `16,390` 的 `6.6%`,第四大类)/ 0009 `+149 / -9 / 改类 0`(净 `+140`,占比 **`+0.2pp`,与 `ui` 并列本期占比增速最快两类**)/ `916` owners(单件 `91%`)。数据截止 `edb224dca`(2026-12-19);实时星标/下载见 [`_data/health.md`](../_data/health.md)(`2026-12-19` 快照),状态词定义见 [`../AGENTS.md`](../AGENTS.md) §三。

![view_workflow 插件图谱](plugin-map.svg)

## 读者与价值

- **谁该读**:想把 agent 从"单轮问答"升级成"多角色团队、可追踪任务板、受控流程或 profile 级治理"的工程负责人与个人开发者;以及做多 Agent 编排、任务看板、工作流引擎或垂类工作台的插件作者。
- **解决什么**:多 agent 分工靠手写提示词、任务状态散在聊天记录里、模型自审自过缺乏人工验收闸、以及宿主高星外接引擎与真实插件采用度混为一谈。
- **适用面**:单团队/单仓、有专人跟进宿主版本、能接受跨插件协议尚未收敛的环境;不适合跨组织多租户、强 OS 级写隔离合规或要求零维护开箱即用的组织。
- **业务价值**:直接拿走 8 张源码级单卡的四种状态权威、人验收硬闸门、QuickJS effect cache 恢复语义、profile 级证据账本与版本断代避坑清单(显式标清 `AI-Novel-Writer` 已冻结、`dsh_workflow`/`agent-team-gui` 需改造)。当前唯一跑出真实社区衍生的原生锚是 `agent-teams`,但它开放的是磁盘文件与配置行而非调度协议。
- **状态优先与抽样框**:`AI-Novel-Writer` 已标 **冻结(`frozen`)**(0.1.0、6 个 peer 在 0.2.x 不存在),**不建议新装**;`dsh_workflow`(main 停在 0.1.2、0.2.x 只读路径 fail-closed)与 `agent-team-gui`(21 个 peer 全钉 0.1.5.x)标 **需注意(`watch`)**,须改造后使用;其余 5 张活跃。抽样框为**目的性抽样**(锚 + 机制例外),不能用于估计领域内比例。

> **怎么读上方图谱**:顶部深色锚行展示核心锚卡(`✦` 为实时星标),下方按 4 个子分类分带排列。卡片标 `边` = 2026-08-19 冻结边车星标(⚠ 历史值)、`实` = 最新实测快照星标、`↓` = npm 月下载、`扩` = `delta` ③b 第三方提及候选、`★/★★/★★★` = 证据级;状态词(需注意/冻结)供避坑,未标 = 活跃。点击卡片进单卡,不支持 SVG 内链时从下方卡表与子分类目录进入。

## 卡表(8 张,全部 ★★★)

| 子分类 | 单卡 | 状态 | 一句话 | 声量(2026-12-19 实测 / ⚠ 08-19 边车) | 第三方候选(`edb224dca`) |
|---|---|---|---|---|---|
| [external-engine](external-engine/README.md) | [01-ouroboros](external-engine/01-ouroboros.md) ★★★ | active | 24 行纯配置 YAML 挂 39 万行 Python 引擎(36 MCP 工具);零 JS 代码 | `6,450★`*(主仓) / 未发 npm · ⚠ `5,565★` | `0` |
| [external-engine](external-engine/README.md) | [02-tongflow](external-engine/02-tongflow.md) ★★★ | active | 影视生产流水线;1,039 行 DSH 适配 + 内联 Studio,引擎在 Python 侧 | `976★`*(主仓) / `2,514/月` · ⚠ `860★` | `0` |
| [multi-agent](multi-agent/README.md) | [01-agent-teams](multi-agent/01-agent-teams.md) ★★★ | active | 队长=当前会话,成员=continuable subagent,任务板=`.agent-teams/team.json` | `3,388★` / `72,237/月` · ⚠ `573★` | 窄词 `2`(宽正则确证 `6` 真衍生) |
| [multi-agent](multi-agent/README.md) | [02-dsh-taskboard](multi-agent/02-dsh-taskboard.md) ★★★ | active | 本地 SQLite 单一权威 + 8 个窄工具(无 `accept`),验收权锁在人手里 | `301★` / `1,302/月` · ⚠ `40★` | `0`(同词 11 条为祖先/独立同类) |
| [multi-agent](multi-agent/README.md) | [03-dsh-workflow](multi-agent/03-dsh-workflow.md) ★★★ | **watch** | QuickJS 独立堆 capsule + 内容寻址 effect cache 回放续跑(0.2.x 只读 fail-closed) | `160★` / 未发 npm · ⚠ `82★` | `0` |
| [multi-agent](multi-agent/README.md) | [04-agent-team-gui](multi-agent/04-agent-team-gui.md) ★★★ | **watch** | Settings 8 表持久小队 + 有界 DAG + Run Center 逐成员 token(钉 `0.1.5.x`) | `265★` / 未发 npm · ⚠ `84★` | `0` |
| [governance](governance/README.md) | [01-odai](governance/01-odai.md) ★★★ | active | 1.4 万行 profile 治理运行时:五问提示 + 职责状态机 + 独立 JSONL 证据账本 | `131★`*(主仓) / `3,003/月` · ⚠ `89★` | `0` |
| [vertical-preset](vertical-preset/README.md) | [01-ai-novel-writer](vertical-preset/01-ai-novel-writer.md) ★★★ | **frozen** | 独立重写的小说 preset 工作台(V1 审批直写 / V2 SQLite 提案箱);已冻结勿新装 | `3,416★`*(Pagekin 主仓) / `1,436/月` · ⚠ `393★` | `0` |

> 主动式 agent 已从本册升级为独立前沿专题 [**view_proactive_agent**](../view_proactive_agent/README.md),本册不再重复收编。

## 快照

第四大类,Sync 0009 共 **1,074 条**(占全量 `16,390` 的 `6.6%`):上期 934 → 新增 **149** / 删除 **9** / 改类 **0**(净 `+140`),占比 **`+0.2pp`**(**与 `ui` 并列本期全表占比增速最快的两大类目**,明显提速);独立 owners **916**(单件占比 **91%**)。全仓「任务/项目管理」标签本期 `+198`(1,777 → 1,975),居各技术标签增速前三。

## 子分类(册内目录)

| 子分类 | 定义 | 成员数(已确认) | 已立卡 |
|--------|------|----------------|---:|
| [external-engine](external-engine/README.md) | 挂外部引擎:配置包 + MCP 桥接 | 3 例,第三方提及全为 0 | 2 (全部 ★★★) |
| [multi-agent](multi-agent/README.md) | 多智能体编排:团队、任务板、角色 | 5 例 | 4 (全部 ★★★) |
| [governance](governance/README.md) | profile 级治理与路由:准入、证据、验收 | 1 例 | 1 (★★★) |
| [vertical-preset](vertical-preset/README.md) | 垂直工作台与预设 | 2 例 | 1 (★★★) |

## 本期动向(Sync 0009,`9dd2d8e54 → edb224dca`)

新增 **149 条**,占比 `+0.2pp` 与 `ui` 同步加速;0009 增量雷达(2026-12-19)在 workflow 扫出多条过线新苗子:

- **DSH 原生编排与团队新星**:`kanghelyu/dsh-deepseek-flow`(113★ `dsh-native`,npm `857/月`)、`LittleChenLiya/teamlead`(74★ `dsh-native`,npm `4,490/月`)、`zaki-zeyi/dsh-follow`(21★ `dsh-native`)、`kafuuchino2006/dsh-continuous-mode`(16★ `dsh-native`)、`jfanliu/dsh-orch-mode`(12★ `dsh-native`),以及持续放量的拖拽/画布与队列任务编排(含前期出现的 `czyt1988/dsh-workflow-orchestrator`、`Oak-liuhj/dsh-taskflow`、`Wasabi2575/dsh-workflow-canvas` 等)。
- **外部已有项目扎堆补 DSH 接入**:`TheAceTeam/AceHarness#dsh-aceharness`(102★ `pre-dsh-host`)、`Wooooooooood/ai-fiction-writer`(88★ `pre-dsh-host`,npm `442/月`,垂直小说方向新入场者)、`Chip-G0202/PaperEcho#dsh-paperecho`(78★ `pre-dsh-host`,学术论文垂类)。
- **跨类溢出**:`superagent` 描述候选在 0009 新增 `Jon-Gaara/dsh-agent-orchestrator` 落入 `workflow`,说明主动式工单派活与常规工作流编排仍在互相渗透。

## 稳定性判读

**头部断层最大、但"一超"不是锚**:`ouroboros`(`6,450★` 主仓,⚠ 08-19 边车 `5,565★`)读源码后判定为**明星而非锚**——它是 24 行有效 YAML 的纯配置包,挂在 39 万行 Python 外部引擎上,全表零第三方提及。workflow 的真实格局仍是**"外部明星在前、原生真锚初现、调度协议缺位"**:

- **三个高星主仓背书都不是插件自身热度**:`ouroboros`(`6,450★`)属于支持 15 个 runtime 的引擎,`Pagekin / AI-Novel-Writer`(`3,416★`)属于桌面写作主应用且插件 `0.1.0` 已冻结,`tongflow`(`976★`)属于影视生产流水线;三者的 DSH 适配层第三方提及全为 0。
- **唯一原生千星真锚在 `multi-agent`,但扩散仍停在文件/配置层**:`NanmiCoder/dsh-agent-teams` 实测已达 **`3,388★` / npm `72,237/月`**,存量确证 6 条真衍生/硬依赖,但多数只接它的 `cordis.patch.yml` 行 id 或磁盘 `team.json`,无人复用其 `attemptId` 代次、停放或冷恢复调度语义。
- **四种状态权威并行,尚未收敛成协议**:除 `agent-teams` 的文件板外,`DSH-taskboard`(`301★ / 1,302/月`)用本地 SQLite + 8 窄工具把验收权锁在人手里;`dsh_workflow`(`160★`,watch)把工作流做成 QuickJS 程序 + 内容寻址 effect cache;`agent-team-gui`(`265★`,watch)把小队放进 Settings 8 表持久化;`odai`(`131★ / 3,003/月`)则走 profile 级五问治理 + 独立 JSONL 证据账本。

**结论**:workflow 供给端在 0009 明显加速(`+0.2pp`,新增 149 条且冒出 `dsh-deepseek-flow`、`teamlead` 等原生新星),但真正的协议级锚仍只有半步成型的 **`agent-teams`**;下一轮重点观察谁的 schema / 事件 / 调度状态机开始被第三方真正复用。
