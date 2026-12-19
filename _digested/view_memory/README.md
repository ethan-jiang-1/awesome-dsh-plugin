# view_memory — 记忆与知识库

> 状态:**已立册,8 张单卡(全部 ★★★ 源码级,含 OpenViking 本轮升级)**。`667` 条(占全量 `16,390` 的 `4.1%`)/ 0009 `+62 / -11 / 改类 0`(净 `+51`,占比 `−0.1pp`)/ `631` owners(单件 `95%`)。数据截止 `edb224dca`(2026-12-19);实时星标/下载见 [`_data/health.md`](../_data/health.md)(`2026-12-19` 快照),状态词定义见 [`../AGENTS.md`](../AGENTS.md) §三。

![view_memory 插件图谱](plugin-map.svg)

## 读者与价值

- **谁该读**:要长期记忆/RAG、不想每次重述上下文的开发者与团队;以及设计记忆后端、隐私开关或 `ctx.memory` 协议的插件作者。
- **解决什么**:知识散落在会话/笔记/外部服务;跨会话失忆;宿主背书型项目把主仓星标混成插件热度;外部托管服务带来隐私外发与锁定风险。
- **适用面**:本地优先、可自托管、能接受召回不完美且愿意先厘清数据落点的个人与小团队;不适合默认即上传却要求零外发的强合规环境,也不适合指望装上即零误召的场景。
- **业务价值**:直接拿走 8 张源码级单卡的真实数据落点、注入不破前缀缓存手法、离线队列/审批审计与并发边界,避开“装完默认上传云端”“把宿主高星当插件采用度”两类陷阱。先看"数据存哪",再看机制。
- **状态优先与抽样框**:本册 8 张 ★★★ 单卡当前均为 `active`;抽样框为**目的性抽样**(锚 + 机制例外),不能用于估计领域内比例。

> **怎么读上方图谱**:顶部深色锚行展示核心锚卡(`✦` 为实时星标),下方按 3 个子分类分带排列。卡片标 `边` = 2026-08-19 冻结边车星标(⚠ 历史值)、`实` = 最新实测快照星标、`↓` = npm 月下载、`扩` = `delta` ③b 第三方提及候选、`★/★★/★★★` = 证据级;未标状态词 = 活跃。点击图中卡片进单卡,渲染器不支持 SVG 内链时用下方卡表与子分类目录进入。

## 卡表(8 张,全部 ★★★)

| 子分类 | 单卡 | 一句话 | 声量(2026-12-19 实测 / ⚠ 08-19 边车) | 第三方候选(`edb224dca`) |
|---|---|---|---|---|
| [host-backed](host-backed/README.md) | [01-hindsight](host-backed/01-hindsight.md) ★★★ | 跨 48 宿主薄适配层;服务端/配置即接口标准,默认 Cloud 上传 | `74,993★`*(主仓) / `106,405/月` · ⚠ `20,218★` | `15`(12 同名 + 3 描述) |
| [host-backed](host-backed/README.md) | [02-openviking](host-backed/02-openviking.md) ★★★ | 跨 7 宿主共享内核 + `openvikingMemory` 隐私服务 + stdio MCP 代理 | `43,854★`*(主仓) / `43,981/月` · ⚠ `29,567★` | `6`(4 同名 + 2 描述) |
| [host-backed](host-backed/README.md) | [03-misakanet](host-backed/03-misakanet.md) ★★★ | 跨 13 宿主失败知识库;DSH 仅一行托管 MCP + 3,005 行面板 | `548★`*(主仓) / `7,140/月` · ⚠ `407★` | `0` |
| [host-backed](host-backed/README.md) | [04-flowix](host-backed/04-flowix.md) ★★★ | **反向 host**:Flowix 桌面端自己发行 DSH,插件是内部 memo 抽屉 | `532★`*(主仓) / 未发 npm · ⚠ `320★` | `0` |
| [local-store](local-store/README.md) | [01-dsh-mnemon](local-store/01-dsh-mnemon.md) ★★★ | 41k 行 DSH 原生组合记忆框架;默认本地 + Go `mnemon` CLI,9 Provider 可插拔 | `1,288★` / `169,218/月` · ⚠ `109★` | `7` 描述候选(存量确证 4 硬依赖) |
| [local-store](local-store/README.md) | [02-dsh-memento](local-store/02-dsh-memento.md) ★★★ | 零依赖 `node:sqlite` + 审批/审计 + 冻结快照 + 22 例协议套件 | `147★` / `8,470/月` · ⚠ `58★` | `1` 描述候选(实证 0 采纳) |
| [local-store](local-store/README.md) | [03-engramory](local-store/03-engramory.md) ★★★ | 纯 Markdown 目录约定;DSH 侧 0 工具,唯一硬拒绝是 `tools.guard` 上限 | `223★`*(多宿主仓) / `6,470/月` · ⚠ `160★` | `1`(同名重写,非依赖) |
| [context-shaping](context-shaping/README.md) | [01-dsh-auto-memory](context-shaping/01-dsh-auto-memory.md) ★★★ | 宿主侧 LR 判定核 + 固定边界尾注 + 水位换窗 18k 字交接 | `217★` / `15,024/月` · ⚠ `16★` | `0` |

> 未立卡观察池:本地存储 `Phant0Meow/dsh-meow-memory`(`412★`,2026-11-27 实测,⚠ 边车 `13★`)、`XieZongChen/dsh-md-notes`,上下文整形 `LoserFox/distill`,以及 0009 雷达新冒头条目(见下方「本期动向」)。

## 快照

中盘类目,Sync 0009 共 **667 条**(占全量 `16,390` 的 `4.1%`):上期 616 → 新增 **62** / 删除 **11** / 改类 **0**(净 `+51`),占比 `−0.1pp` 保持匀速;独立 owners **631**(单件占比 **95%**),供给高度分散。

## 子分类(册内目录)

| 子分类 | 定义 | 成员数(已确认) | 已立卡 |
|--------|------|----------------|---:|
| [host-backed](host-backed/README.md) | 外部记忆系统适配(宿主背书陷阱) | 4 例,`edb224dca` 合计 21 个第三方候选(15 hindsight + 6 OpenViking) | 4 (全部 ★★★) |
| [local-store](local-store/README.md) | 本地存储与检索(SQLite / Markdown) | 5 例 | 3 (全部 ★★★) |
| [context-shaping](context-shaping/README.md) | 上下文整形与蒸馏 | 2 例 | 1 (★★★) |

## 本期动向(Sync 0009,`9dd2d8e54 → edb224dca`)

新增 **62 条**(含 62 个新仓被 0009 增量雷达全量扫描):

- **两股真实增量信号**:
  1. **宿主侧外部系统的伴生扩展继续外溢**:`hindsight` 第三方候选升至 **15**(+1:`xinspark/dsh-hindsight-studio`),`OpenViking` 升至 **6**(+2:`superpenshine/dsh-openviking-su` 多账户切换、`huaiaishuai/dsh-memory-box` 离线队列看板)——本轮已将 OpenViking 升级为 **★★★ 源码卡**,源码证实其暴露的 `openvikingMemory` 服务与 `~/.openviking/pending/` 队列正是社区伴生插件的真实落脚点。
  2. **本地优先与跨宿主新苗子**:0009 增量雷达(2026-12-19)在 memory 录得 `Dataojitori/horon`(288★ `pre-dsh-host`,npm `1,879/月`)、`PersistentJZH/dsh-memory-bond`(45★ `dsh-native`,npm `2,539/月`)、`YaoQC-Ai/dsh-temporal-memory`(20★ `dsh-native`)、`Dawncoral/wallaby-memory`(15★)。
- **标签增速**:全仓「RAG/知识库」标签本期 `+102`(1,114 → 1,216),「上下文/会话工程」本期 `+143`(1,091 → 1,234),记忆与会话交界带供给持续增长;现有 3 个子分类足够承接,暂不新开子分类。

## ⚠ 隐私提示

本领域三个头部(hindsight、OpenViking、MisakaNet)都依赖**外部服务**:hindsight 默认后端为 Cloud,装完即上传会话内容;OpenViking 默认连 `http://127.0.0.1:1933` 或远端 `ovcli.conf` 服务端,离线队列 `~/.openviking/pending/` 明文落盘且隐私模式切换不回溯删除已发记录;MisakaNet 默认 MCP 指向 `misakanet.org`,把查询前 80 字符写入托管端 `search_signals`。本地型中 engramory、auto-memory 为明文 Markdown 落盘,放在 Git 仓库内必须 `.gitignore`。选用任何记忆插件前,**先确认数据存哪**比看功能清单更要紧。

## 稳定性判读

memory 的头部被三个宿主/主项目背书条目占据,读数时必须**把"宿主项目火"与"DSH 插件被用"分开**(口径见 [`_method/00-index.md`](../_method/00-index.md) 与 [`_method/02-anchor-metrics.md`](../_method/02-anchor-metrics.md))。经过全部 8 张 ★★★ 源码卡交叉验证:

- **外部宿主侧分化出两条路**:`hindsight`(15 候选,npm `106,405/月`)靠「服务端 API + 固定配置文件 + bank 命名」形成跨宿主标准;`OpenViking`(6 候选,npm `43,981/月`)凭 `openvikingMemory` Cordis 服务与离线写入队列,从“官方对接示例”长出了控制面伴生插件环;`MisakaNet`(548★ 主仓,扩散 0)与 `flowix`(532★ 桌面端反向发行 DSH,扩散 0)则属外来产品的自有接入点。
- **社区原生侧已有真千星锚,但尚未一统**:扣除宿主背书后,纯 DSH 仓真实头部是 **`dsh-mnemon`**(`1,288★ / 169,218/月`,7 个描述候选、存量确证 4 条硬依赖),其次是 `dsh-auto-memory`(`217★ / 15,024/月`)、`engramory`(`223★` 多宿主仓 / `6,470/月`,1 条照文档重写)与 `dsh-memento`(`147★ / 8,470/月`,22 例协议套件尚未被第三方采纳);未立卡的 `dsh-meow-memory` 亦在 2026-11-27 全量星标快照达到 `412★`。**社区本地存储方案仍在框架(`mnemon`)、协议(`memento`)、纯 Markdown 约定(`engramory`)与宿主规则(`auto-memory`)四条路线上并行竞争。**
