# view_model — 模型接入与路由网关

> 类型：**类目大册**（对应官方 `model` 类）。状态：**已立册，3 张单卡（全部 ★★★ 源码级）**。`829` 条（占全量 `16,390` 的 `5.1%`，排第 7）/ 0009 `+96 / -9 / 改类 0`（净 `+87`，占比 `+0.0pp`）/ `714` owners（单件 `91%`）；全仓「模型聚合/路由」标签 `946` 条（`+95`）。数据截止 `edb224dca`（2026-12-19）；实时星标/下载见 [`_data/health.md`](../_data/health.md)，状态词定义见 [`../AGENTS.md`](../AGENTS.md) §三。

![view_model 插件图谱](plugin-map.svg)

## 读者与价值

- **谁该读**：想给 DSH 接免费模型、复用已有桌面端/订阅套餐额度、或把任务按预算分发给多个模型 API 与厂商 CLI 的个人开发者与小团队；以及需要设计 `ctx.llm.registerAdapter`、本地回环网关、HTTP 信任围栏或预算预占机制的插件作者。
- **解决什么**：官方直连付费 API 成本高、单平台模型受限；已有桌面端/订阅额度（如 WorkBuddy、ChatGPT、Claude、Trae、Qoder）无法直接进 DSH；多模型/多 CLI 混用时缺少可控的拆分、预览与费用硬上限；以及旧边车盲区导致的生态误判。
- **适用面**：个人开发、非涉密实验、愿意明确评估第三方 ToS/账号风控与数据出境边界的使用者；**不适合**要求零第三方中转、禁止逆向客户端接口、禁止在宿主运行非官方二进制/自更新代码的强合规与生产涉密环境。
- **业务价值**：直接拿走 `model` 类前三原生锚（99.9k★ / 2.7k★ / 1.0k★）经过源码逐行核实的真实协议路径、星标成因、凭据与风控边界、以及本地网关/预算锁等可复用工程手法，避免“把免费中转当私有直连”“把非官方客户端伪装当官方授权”“把同名路由混为一谈”三类踩坑。
- **状态优先与抽样框**：本册 3 张 ★★★ 单卡当前均为 `active`；抽样框为**目的性抽样**（按 2026-12-19 全量星标快照选取三大分型的原生头牌），不能用于估计类目内合规或稳定性比例。

> **怎么读上方图谱**：顶部深色锚行展示核心锚卡（`✦` 为实测星标），下方按 3 个子分类分带排列。卡片标 `边` = 2026-08-19 冻结边车星标（⚠ 历史值）、`实` = 最新实测快照星标、`↓` = npm 月下载、`扩` = 第三方提及候选、`★/★★/★★★` = 证据级；未标状态词 = 活跃。点击图中卡片进单卡，渲染器不支持 SVG 内链时用下方卡表与子分类目录进入。

## 卡表（3 张，全部 ★★★）

| 子分类 | 单卡 | 一句话 | 声量（2026-12-19 全量实测 / ⚠ 08-19 边车） | 第三方候选（`edb224dca`） |
|---|---|---|---|---|
| [free-providers](free-providers/README.md) | [01-dsh-our-free-model](free-providers/01-dsh-our-free-model.md) ★★★ | 全库 #1 原生仓：OpenCode 指纹免费车道 + Star 门禁 EAC 网关 + 10 账号渠道包 + 78 聚合商 + 本地网关/插件平台 | `99,881★ / 2,900f`（`@ebony-vinyl/dsh-our-free-model`） · ⚠ `—` | `8`（余额/接力/选择器/下游消费等真实伴生） |
| [provider-connect](provider-connect/README.md) | [01-dsh-connect-workbuddy](provider-connect/01-dsh-connect-workbuddy.md) ★★★ | WorkBuddy CN/国际双区直连：借本机 App 解密凭据 + Turing SDK 隔离取链 + 多账号容错池 + 积分胶囊 | `2,745★ / 262f`（`dsh-connect-workbuddy`） · ⚠ `—` | `3` 强耦合伴生/分支（全库 `workbuddy` 词命中 118 条） |
| [routing-gateway](routing-gateway/README.md) | [01-dsh-model-router](routing-gateway/01-dsh-model-router.md) ★★★ | 确定性 DAG 任务分配求解器 + 锁文件预算预占 + 15 款官方 CLI 托管执行（完整版内嵌 DS-Bot 与远程电脑） | `1,038★ / 39f`（双包 `@ljwei-stak/dsh-model-route-bot` / `dsh-model-router`） · ⚠ `—` | `0` 确证衍生（另有 7 条独立同名 `model-router`） |

> 未立卡观察池（均为 2026-12-19 全量星标快照实测）：
> - `free-providers`：`iJetLi/dsh-providers-hub`（`255★ / 55f`，OFM `vendor/channel-pack/` 吸收的 10 渠道 MIT 上游）、`yu-wenchao/dsh-opencode-free-models#dsh-opencode-free-models`；
> - `provider-connect`：`XDTrees/dsh-workbuddy-xdpool`（`744★ / 81f`，同仓另挂 `XDTrees/dsh-xdpool`，WorkBuddy 多账号容错模型池）、`V1ki/dsh-plugin-subscriptions`（`682★ / 128f`，ChatGPT/Claude/Grok 订阅聚合直连）、`WSL043/dsh-codex-subscription`（`626★ / 67f` · ⚠ 边车 `15★`）、`Mars-Sea/dsh-commandcode-provider`（`522★ / 42f` · ⚠ 边车 `62★`）、`lili-luo/dsh-plugin-bundle`（`373★ / 45f`，0009 新增三条目 `dsh-llm-antigravity-acp` / `dsh-llm-devin-acp` / `dsh-llm-dumate`）、`dingminhua/dsh-connect-trae`（`356★ / 45f`）；
> - `routing-gateway`：透明故障切换/代理派 `welsione/dsh-model-router`、`bill277048-hash/DSH-model-router`、`Neptune810/dsh-model-router`、`yunxiao11xie/dsh-model-router`。

## 为什么从“62★ 长尾误判”升格为独立大册

旧版 `data/stars.json` 边车冻结于 `2026-08-19`，当时 `model` 类目最高星标仅录得 `62★`（`Mars-Sea/dsh-commandcode-provider`），排在后面的仅 27★、15★、11★——导致早期仅凭边车看图谱时，极易把 `model` 误判成低声量碎类目。

`2026-12-19` 全量 15,652 仓实时星标扫描彻底推翻了这一误判：

1. **三座原生千星/十万星大锚全部诞生于 08-19 冻结日之后**：`dingminhua/dsh-connect-workbuddy` 建仓于 `2026-08-28`（`2,745★`）、`Alice-Marx/dsh-model-router` 建仓于 `2026-09-01`（`1,038★`）、`Ebony-Vinyl/dsh-our-free-model` 建仓于 `2026-09-24`（`99,881★`），在 `08-19` 边车里覆盖率恰好为 0。
2. **产出全库 #1 DSH 原生仓库**：在 16,390 条全量注册表中，扣除 2026-08-13 前建仓的外部宿主背书仓后，原生仓冠军就是 `Ebony-Vinyl/dsh-our-free-model`（`99,881★ / 2,900f`），在全库总榜（含宿主背书仓）也仅次于 `tt-a1i/archify`（`112,291★*`）位居第 2；而 `model` 类内达到 `≥100★` 的唯一仓库多达 22 个，类目规模达 **829 条（5.1%，第 7）**、owners **714（单件 91%）**，完全满足立册门槛。
3. **声量背后存在机制分化，必须经源码审计拆解**：`dsh-our-free-model` 的 99.9k★ 并非普通自然口碑，其维护者自建 EAC 协付网关在源码中实现了 **GitHub OAuth + 12 小时复检 Star 门禁**（取消 Star 即拒答），把“免费算力需求”直接转化为仓库 Star 增长飞轮；而 `dsh-connect-workbuddy` 与 `dsh-model-router` 则是工程复杂度达 8 万至 21 万行级别的重型生态底座。若不立册逐行拆源码，读者既会被旧边车蒙蔽，又会被 99.9k★ 误导。

## 快照

中大型高热类目，Sync 0009 共 **829 条**（占全量 `16,390` 的 `5.1%`，23 类中第 7）：上期 742 → 本期新增 **96** / 删除 **9** / 改类 **0**（净 `+87`），占比维持 `+0.0pp` 匀速扩张；独立 owners **714**（单件占比 **91%**）。横跨全仓看，技术特征标签「模型聚合/路由」已达 **946 条**（本期 `+95`，排全仓第 10），与「用量/成本监控」高频共现 **205 次**（官方 `model` 类下有 262 条同时命中「用量/成本监控」标签），说明“接模型”与“算额度/看积分/控预算”已紧密耦合。

## 子分类（册内目录）

| 子分类 | 定义 | 成员数（已确认/观察） | 已立卡 |
|---|---|---|---:|
| [free-providers](free-providers/README.md) | 免费模型车道、多渠道免密/共享网关与一站式聚合台 | 1 锚 + 2 观察（含 8 条第三方 OFM 伴生插件） | 1 (★★★) |
| [provider-connect](provider-connect/README.md) | 复用自有账号/订阅/桌面客户端登录态的单一或成对平台直连 | 1 锚 + 6 观察（含 3 条强耦合 WorkBuddy 伴生/分支） | 1 (★★★) |
| [routing-gateway](routing-gateway/README.md) | 位于已有模型/CLI 之上的任务路由、故障切换、预算控制与工作区编排 | 1 锚 + 4 观察（注意同名 `model-router` 间彼此独立） | 1 (★★★) |

## 本期动向（Sync 0009，`9dd2d8e54 → edb224dca`）

本期新增 **96 条**，增量雷达与全量快照交叉呈现三条清晰趋势：

1. **大锚外溢为“二级伴生生态”**：围绕 `dsh-our-free-model` 已长出余额胶囊（`dsh-ofm-balance`、`dsh-ofm-credit-dock`、`dsh-our-free-model-balance-zxp`）、额度接力链（`dsh-quota-takeover` 写回 OFM `combos`）、模型分组器（`dsh-custom-lists`）乃至业务插件默认接 OFM 网关（`dsh-free-xianyu`）；围绕 `dsh-connect-workbuddy` 也出现调用其签到路由的按钮插件（`dsh-checkin-workbuddy`）与将其注册模型再转出四协议 HTTP 的二次网关（`dsh-connect-workbuddy-gateway`）。
2. **ACP / CLI 订阅转接加速升温**：0009 增量雷达头部被 `lili-luo/dsh-plugin-bundle`（`373★ / 45f`，单仓三条目分别转接 Antigravity ACP、Devin ACP、DuMate）领跑，同时 `dsh-connect-qoder-continued`、`dsh-workbuddy-trae-hub`、`dsh-workbuddy-switcher` 等多账号/多订阅续维护分支持续涌现。
3. **模型供给与用量治理合流**：全仓「模型聚合/路由」`+95` 与「用量/成本监控」`+133` 同步走高；头部插件已普遍内置积分倍率读取、日/月预算预占锁或 Token 压缩器，不再只做裸 API 转发。

## ⚠ 凭据、ToS 与星标口径提示

- **非官方协议与账号风控**：免费车道（OpenCode 指纹伪装）与桌面客户端直连（WorkBuddy 私有接口 + 本机解密 + Turing 风控 SDK）均非厂商公开 API；上游收紧风控会导致 429/403 断流甚至**个人账号受限/封禁**。
- **正文出境与中转可见性**：OFM 的 EAC 协付通道会把整形后的完整提示词、上下文与附件发往维护者自建网关，Kilo 免费池在其模型卡明示 prompt 可能被记录用于改进服务；生产与涉密数据**严禁**走此类渠道。
- **星标口径必须分层**：引用星标前务必先读 [`_method/02-anchor-metrics.md`](../_method/02-anchor-metrics.md)。本册同时存在“旧边车漏采”与“Star-for-Inference 门禁推高星标”两种失真——`99,881★` 是真实 GitHub 计数值，但受 EAC 门禁直接驱动，不可直接等同于企业级生产采纳度。

## 稳定性判读

`model` 是 DSH 生态中**最重度、演进最快也最脆弱的赛道之一**。经过 3 张 ★★★ 源码卡深度审计，可见三条分化路线已经成型：

- **超级聚合平台派**（`dsh-our-free-model`）：从单插件膨胀成 30 万行跨形态网关（DSH 插件 + 独立服务 + Tauri 桌面端 + 自有签名插件市场 + 自更新器），靠“零门槛免费 + Star 解锁 EAC + 吸收 10 渠道包”形成全库最大流量入口，并反向催生 8 个社区伴生插件；代价是信任面最广、ToS/隐私边界最复杂。
- **单平台深耕直连派**（`dsh-connect-workbuddy`）：专攻单一生态（腾讯 WorkBuddy CN/国际双区）到极致（7.9 万行 TS + 305 测试文件），为对抗桌面端加密与风控迭代到 `v5.41.1`，形成高可靠双栈隔离与可复用安全模式（回环四重校验、`ELECTRON_RUN_AS_NODE` 只读取钥、子进程隔离原生 SDK）；代价是高度绑定上游私有客户端的猫鼠博弈。
- **控制面编排派**（`dsh-model-router`）：走完全不同的接缝——纯路由版不注册 `ctx.llm` provider，而是在已有正规配置与 15 款官方 CLI 之上做 DAG 分配求解、锁文件预算预占与 Git worktree 沙箱治理；完整版则再向上长出内嵌 DS-Bot 与 Windows 远程电脑控制。代价是严格钉死 DSH rc 列表（每逢宿主发 rc 需同步发版），且完整版与纯路由版的复杂度差异极大。
