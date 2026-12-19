# view_session — 会话管理

> 状态:**已立册,8 张单卡(全部 ★★★ 源码级)**。`1,293` 条(占全量 `16,390` 的 `7.9%`,第三大类)/ 0009 `+159 / -20 / 改类 +1`(净 `+140`,占比 `+0.1pp`)/ `1,170` owners(单件 `92%`)。数据截止 `edb224dca`(2026-12-19);实时星标/下载见 [`_data/health.md`](../_data/health.md)(`2026-12-19` 快照),状态词定义见 [`../AGENTS.md`](../AGENTS.md) §三。

![view_session 插件图谱](plugin-map.svg)

## 读者与价值

- **谁该读**:单条会话极长容易撞窗口、需要把旧工具聊天记录迁进 DSH、或经常想把工作区与对话同步回退的开发者;以及设计压缩代理、会话迁移或分支编辑插件的作者。
- **解决什么**:长会话爆窗与前缀缓存频繁失效、换 agent 历史带不过来、DSH append-only 日志导致改错一轮只能重开、以及跨实例会话无法直投指令。
- **适用面**:本地/桌面重度使用、能接受各家格式差异与版本漂移的个人与小团队;不适合把「本地压缩代理」或「未脱敏导入/导出」直接放进强合规零外发内网的场景。
- **业务价值**:直接拿走 8 张源码级单卡的真实接入契约、主动压缩替代 vs 被动无损归档两条路线、回退不污染 `.git` / 不破坏 append-only 日志的工程做法、以及各路线的失败模式与版本断代避坑表(已标出 `message-edit` 停更勿新装与 `dsh-infinite-gen-4` 注册表描述严重过时)。压缩、导入导出、回退编辑与跨实例互连是本册四条主线。
- **状态优先与抽样框**:`message-edit` 已标 **停更(`stale`)**(最后 push 2026-08-16、0 测试、0.2.x 上 3 处疑似不兼容),**不建议新装**,仅留作"消息级分支"机制参考;其余 7 张均活跃。抽样框为**目的性抽样**(锚 + 机制例外),不能用于估计领域内比例。

> **怎么读上方图谱**:顶部深色锚行展示核心锚卡(`✦` 为实时星标),下方按 4 个子分类分带排列。卡片标 `边` = 2026-08-19 冻结边车星标(⚠ 历史值)、`实` = 最新实测快照星标、`↓` = npm 月下载、`扩` = `delta` ③b 第三方提及候选、`★/★★/★★★` = 证据级;状态词(停更等)供避坑,未标 = 活跃。点击卡片进单卡,不支持 SVG 内链时从下方卡表与子分类目录进入。

## 卡表(8 张,全部 ★★★)

| 子分类 | 单卡 | 状态 | 一句话 | 声量(2026-12-19 实测 / ⚠ 08-19 边车) | 第三方候选(`edb224dca`) |
|---|---|---|---|---|---|
| [compression](compression/README.md) | [01-billion-context](compression/01-billion-context.md) ★★★ | active | 本地 HTTP 压缩代理 + 26k 行 `acp-kernel`;常驻 gate 顶掉宿主原生自动压缩 | `9,555★`*(主仓) / `3.08M/月` · ⚠ 无记录 | `9`(2 同名 + 7 描述) |
| [compression](compression/README.md) | [02-dsh-infinite-gen](compression/02-dsh-infinite-gen.md) ★★★ | active | 已从旧破甲提示转型为多宿主逆向台(`dsh-infinite-gen-5` v1.6.3);不抢宿主压缩的被动 SQLite LCM 血缘 DAG 归档 + 抗重放 `ig5dash` + Scoped Core8/Full44 | `5,150★` / 未发 npm · ⚠ 无记录 | `1`(`dsh-ig5-badge-hider`) |
| [import-export](import-export/README.md) | [01-dsh-chat-import](import-export/01-dsh-chat-import.md) ★★★ | active | 42 个纯函数转换器覆盖 38 种来源格式 → 可续聊原生会话 + 4 种反向导出 | `348★` / `18,806/月` · ⚠ `71★` | `0` |
| [import-export](import-export/README.md) | [02-dsh-session-export](import-export/02-dsh-session-export.md) ★★★ | active | 458 行单文件把 live 会话投影成散文 MD/HTML(重启导不出历史,0.2.x 丢系统提示) | `71★`*(目录仓) / `202/月` · ⚠ `42★` | `0` |
| [rewind-edit](rewind-edit/README.md) | [01-dsh-turn-rewind](rewind-edit/01-dsh-turn-rewind.md) ★★★ | active | 每轮开头整树 CAS/Git 私有 ref 快照 + 两步确认还原 + 官方 fork | `161★` / `7,442/月` · ⚠ `83★` | `0` |
| [rewind-edit](rewind-edit/README.md) | [02-dsh-message-edit](rewind-edit/02-dsh-message-edit.md) ★★★ | **stale** | 每次编辑分叉真实子会话,版本树是 `parentSession` 读时投影(**停更勿新装**) | `57★` / `1,715/月` · ⚠ `32★` | `3`(2 fork + 1 vendor) |
| [rewind-edit](rewind-edit/README.md) | [03-dsh-recall-plugin](rewind-edit/03-dsh-recall-plugin.md) ★★★ | active | 逐用户消息影子 git 标签 + 官方 fork,不碰项目 `.git`,可反复回退 | `57★` / `5,680/月` · ⚠ `21★` | `0` |
| [interconnect](interconnect/README.md) | [01-dsh-interconnect](interconnect/01-dsh-interconnect.md) ★★★ | active | 复用宿主 webserver 的共享密钥 WebSocket,文本直投对端 inbox 不共享日志 | `44★` / `1,422/月` · ⚠ `34★` | `0` |

> 未立卡观察池:0009 增量雷达新星 `angel291592/dsh-myintent`(`121★` `dsh-native`)、`liangmianya/dsh-synapse`(`1,331★`,2026-12-19 实测)及会话清理/模式切换簇见下方「本期动向」;此前按注册表旧描述误判为“纯破甲提示”的 `Minglink/dsh-infinite-gen-4`(规范仓 `dsh-infinite-gen-5`,**5,150★**)经源码核验已正式收入 [compression/02-dsh-infinite-gen](compression/02-dsh-infinite-gen.md)。

## 快照

第三大类,Sync 0009 共 **1,293 条**(占全量 `16,390` 的 `7.9%`):上期 1,153 → 新增 **159** / 删除 **20** / 改类 **+1**(净 `+140`),占比 **`+0.1pp`** 温和抬升;独立 owners **1,170**(单件占比 **92%**)。新队列(2026-09-12 起首录)占比 `8.3%`,较存量漂移 `+0.4pp`,供给保持高位。

## 子分类(册内目录)

| 子分类 | 定义 | 成员数(已确认) | 已立卡 |
|--------|------|----------------|---:|
| [compression](compression/README.md) | 上下文压缩与无损压缩回溯(主动代理替代 / 被动事件 DAG 归档) | 2 例 | 2 (全部 ★★★) |
| [import-export](import-export/README.md) | 会话导入导出 | 2 例 | 2 (全部 ★★★) |
| [rewind-edit](rewind-edit/README.md) | 回退与编辑 | 3 例 | 3 (全部 ★★★) |
| [interconnect](interconnect/README.md) | 会话互连 | 1 例 | 1 (★★★) |

## 本期动向(Sync 0009,`9dd2d8e54 → edb224dca`)

新增 **159 条**(同时删除 20 条、改类净 +1):

- **增量雷达重点发现(2026-12-19)**:`angel291592/dsh-myintent`(121★ `dsh-native`,npm `315/月`)、`1Lany2a/dsh-post-owner#dsh-domain-bridge`(19★)、`Jackson-118/dsh-purge`(17★ `dsh-native`)、`Ansellwan/DeepSeekHarness-Session-Delete`(9★ `dsh-native`)、`TeFuirnever/dsh-context-mode-pure`(5★)。
- **命名聚集与场景演化**:`dsh-context` 同名候选在 0009 新增 +4 至 70 条,其中 3 条落入 `session`(`dsh-context-classification`、`dsh-context-mode-pure`、`dsh-context-track`);清理/删除会话、上下文模式切换与历史检索持续放量。全仓「上下文/会话工程」标签本期 `+143`(1,091 → 1,234)。候选子分类 `session-control`(生命周期清理 + 历史检索)继续观察,待出现清晰源码锚后再立目录。

## 稳定性判读

**更正两条旧误判**:早期仅凭 2026-08-19 冻结边车误判过“session 头部只有 83 星、无千星”;同期仅凭注册表旧摘要又把 `Minglink/dsh-infinite-gen-4` 误判为“纯提示词破甲工具”。实时快照与源码审计已一并纠正:session 类既有原生最高星项目 **`Minglink/dsh-infinite-gen-5`**(`5,150★ / 765f`,2026-12-19 实测,实已转型为多宿主逆向工作台并内置零 LLM 被动 SQLite LCM 无损压缩归档),更有跨宿主压缩代理头部 **`ranxianglei/billion-context`**(`9,555★ / 3,076,174/月` ≈ `3.08M/月`,2026-12-19 实测,`9` 个第三方候选);纯 DSH 常规会话工具中 `dsh-chat-import` 也已达 `348★ / 18,806/月`、`dsh-turn-rewind` 达 `161★ / 7,442/月`。

**但真正不变的结构判断是「协议级复用依然最弱」**:八张 ★★★ 单卡读完,无一形成被第三方广泛复用的插件接口协议——
- 只有 `billion-context`(`9` 候选:分叉补丁、委派预设、冲突卸载与 SQLite/快照清理工具)在「代理层与落盘故障模型」上形成了外围生态;
- `dsh-infinite-gen-5`(`1` 伴生:`laurence8023/dsh-ig5-badge-hider`)仅在 UI 徽标位存在外围覆盖,其被动 LCM 压缩归档服务于自身 `ig5_*` 调查会话,未作为通用服务开放给其他插件;
- `message-edit`(`3` 引用:2 活跃 fork + 1 vendor 集成)的数据模型被社区继承,但原仓已停更;
- 其余五路——整轮快照 + fork(`turn-rewind`)、逐消息影子 git(`recall-plugin`)、38 格式兼容导入(`chat-import`)、live 散文导出(`session-export`)、共享密钥 WebSocket(`interconnect`)——全部结构性零扩散,因为交付的是各自私有状态机或一次性格式转换,没有可共用的横向 ABI。

**结论**:session 赛道并非“没声量”,而是**高供给、强分化、协议未收敛**;跨宿主代理层的 `compression` 仍是唯一具备事实标准潜力的支线。
