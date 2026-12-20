---
title: "信任三层：只有文件那一环是硬的"
domain: draw-limit
kind: playbook
positioning: "安装面/运行面/数据面三层监管链，覆盖 0.3.0-rc.4 多根沙箱、读围栏缺口、HTTP 路由准入与个人 Agent 出站四件套。"
takeaway: "披露≠策略≠强制≠判决；0.3.0 补多可写根与路由默认鉴权，但读围栏与网络/进程仍无原生策略。"
read_when: "要判断一个安全插件属于哪一层；或要说明原生到底保证了什么。"
status: observed
updated: 2026-12-19
---
# 01 · 信任三层：只有文件那一环是硬的

> 基线：DSH `0.3.0-rc.4`（388 包）· 名单 @ `edb224dca`（Sync 0009，16,390 条，2026-12-19）· 11 仓固定 commit 见域 README

把 Agent 关进 `workspace-write` 沙箱，很多人就放心让它跑脚本了。**其实在 macOS、Windows 和 Docker Landlock 下，这个沙箱只拦写、不拦读**——Agent 依然能读你的 `~/.ssh`、依然能 `curl` 把东西发出去，而装进来的插件代码压根就跑在沙箱外面。先看这张边界矩阵，再对照官方强制点。

![信任三层与读围栏断层图](./figures/trust-layers-overview.svg)

> **核验坐标**：官方 `@deepseek-ai/dsh-sandbox-policy` / `dsh-sandbox-policy-git` / `dsh-sandbox-windows-acl` / `dsh-sandbox-local` / `dsh-host-webserver` / `dsh-client-connection` / `dsh-tools` / `dsh-user-approval` / `dsh-permission-presets`（`0.3.0-rc.4`）+ 11 仓固定 commit 见域 README「样本坐标」表。

## 1. 命题

> 生态里绝大多数“安全插件”做的是**披露与网关**，而不是**强制**；因为官方只在文件操作上给了强制点，其余边界（安装、网络、进程）必须靠生态自己在 DSH 之外搭。

可证伪点：如果能找到一批插件**不改执行环境、不替换启动器**，却真的阻止了网络外传，命题不成立。

## 2. 杠杆点

| 层 | 强制点 | 阶梯级 | 供给(证据) |
|---|---|---|---|
| 安装面 | `plugin_manager` 安装流程 | 7(市场/协议) | 安装前扫描 31 条 `[CAT]`(检索式见 README 待答问题) |
| 运行面·文件 | 沙箱模式（唯一有策略词汇的维度） | 4(policy)+5(backend) | sandbox 子主题 235 条 `[CAT]` |
| 运行面·网络/进程 | **无** | — | 网关类 46 条 `[CAT]` |
| 运行面·审批 | `ask` 策略 | 4(policy) | 审批/权限 399 条 `[CAT]` |
| 数据面 | `ctx.credentials`、Remote access | 4–5 | 凭据/vault 362 条 `[CAT]` |

## 3. 机制：官方到底强制了什么

### 3.1 文件沙箱：0.3.0-rc.4 补齐多可写根，但仍只拦写、不管网络与进程 `[DSH]`

`dsh-sandbox-policy@0.3.0-rc.4` 的解析优先级保持清晰:

> 已批准的显式模式 **>** 会话最后一条 `sandbox/mode` 事件 **>** 部署默认值（fail-safe 默认 `read-only`）

切换本身是**写进会话日志的一条事件**（`sandbox/mode`），跨重启通过回放保留，两个会话永不共享状态。**权限状态是日志事实，不是实时开关**。

**`0.3.0-rc.4` 触发了本域复核条件（多可写根已原生化）**：

- 配置项 `additionalWritableRoots`（`dsh-sandbox-policy/README.md:49`）与运行时会话级 `ctx.sandboxPolicy.registerWritableRoot(session, directory)`（`README.md:57`、`lib/types/index.d.ts:125`）允许在 `workspace-write` 下授予额外物理绝对目录（插件卸载或显式 dispose 自动撤销，不跨会话/子代理继承，不落盘）；
- 配套推出 `@deepseek-ai/dsh-sandbox-policy-git`（为 linked Git worktree 动态注册共享 `.git` 目录）与 `@deepseek-ai/dsh-sandbox-windows-acl`（Windows 低完整性受限令牌 + 能力 SID ACE 写隔离，**但 Windows 子进程忽略 `additionalWritableRoots`**，仅文件工具遵守）。

**但三条“地基裂缝”依然决定整个生态的安全形状**：

1. **仅限文件效果模式（网络与进程仍无词汇）**——`dsh-sandbox-policy/README.md:162` 原文：`SandboxMode governs file effects; network and process policy are outside its vocabulary, so no knob here restricts them.` agent 在 `read-only` 下仍可 `curl` 外连或起子进程。
2. **`workspace-write` 读围栏断层（只拦写、不拦读）**——实核 `dsh-sandbox-local@0.3.0-rc.4` 与 `dsh-sandbox-windows-acl@0.3.0-rc.4` README：macOS Seatbelt 采用 allow-default + `(deny file-write*)`、Windows ACL 明言 `reads stay unconfined`、Docker 下退化为 Landlock 亦不隔离读；**只有原生 Linux `bwrap` 能配合 `--tmpfs` 隐藏宿主密钥与数据目录**。
3. **运行时多根不持久化**——`registerWritableRoot` 随活会话结束消失，恢复或 fork 后必须重新注册；且若把整个 `.git` 目录授予可写，任务可改写 hooks 供后续宿主 Git 在沙箱外执行（官方 README 显式警示）。

### 3.2 权限预设：两个旋钮，不是一套策略 `[DSH]`

`dsh-permission-presets` 把**沙箱模式**与**审批策略**捆成预设。它的限制很关键:

- **只组合两个机制级旋钮**；固定 Auto 可以额外增加准入行为，但 **agent/profile 选择不属于 `PresetSpec`**
- `custom` 只能推导得出:**无法通过此服务选中或持久化一个具名的 custom 预设**
- 配置预设表在插件生命周期内固定
- **Auto 不能成为默认值**（只在 integration 存活期间存在，且有意不进 `permission` 设置 schema）

也就是说:**权限预设不是策略引擎，是两颗开关的命名组合。** 想表达“哪些工具在哪些目录下可写”这类细粒度策略，官方结构中无处安放。

### 3.3 自动审查：官方唯一的“模型判模型” `[DSH]`

`dsh-experimental-auto-review` 在每次原生或 PTC inner 工具调用前，用**当前 agent 自己的模型**评估待执行动作，按效果分三档:

| 档 | 判定 | 处置 |
|---|---|---|
| low | 项目内操作、精确清理本 Session 创建的对象 | 直接允许（Full access 执行） |
| medium | 不可逆删除既有对象、生产操作、外部写入、安全控制变更 | 需要 human 或**直接父级**明确授权：动作、目标、范围 |
| high | 跨信任边界泄露敏感信息 | **始终拒绝** |

它选择 Auto 时设 `ask` 审批策略，被拒调用转人工；**进程内委派 child 固定 `never` 策略，其拒绝是最终结果**；reviewer 响应不合法或技术失败时**调用失败且从不执行**（fail-closed）。

**但它自己的限制把代价写全了**:

- **不提供文件沙箱**
- **外层 `run_code` transport 及 PTC 程序内直接 Node 效果不经过 inner-tool review** ← 逃生通道
- **模型分类可能出错**，不提供确定性工具豁免、持久 grant、可配置策略或重试层
- 进程外 child 在父委派调用获准后**保留原生权限系统**（即不受 Auto 约束）

**洞察**:官方把“模型判模型”做成了**默认关闭的实验层**，并且明说它可能误放行。这是诚实的做法——但它同时说明：**在 DSH 里，“智能审批”不是被当作安全边界，而是被当作体验优化。**

### 3.4 安装面：最软的强制 `[DSH]`

`dsh-plugin-manager` 的几处原文值得逐条摆:

1. **profile 变更跨会话持久化，已安装的 Host 代码在宿主进程内运行，不受工作区沙箱限制。** ← 插件运行时**完全在工作区沙箱之外**
2. **依赖构建脚本仍需单独批准。**
3. 构建批准机制:Web 插件页可“允许这些脚本并重试”;工具可在用户于对话中批准后通过 `approvedBuilds` 代为授权,**服务只校验待决定的名字,不核实对话中的批准**;授权按包名保存在当前 profile,**允许以宿主用户的权限执行命令**,再次安装失败后仍保留。
4. 版本检查:本地路径直接读 `package.json`;registry spec 用 `pnpm view` 拿 `engines`/`peerDependencies`,**未满足 DSH 版本要求会在 pnpm 运行前失败**;但 **git/tarball spec 必须先抓取,因此只能安装后判定**——此时已恢复清单与锁文件并重装,而**已获准构建脚本的副作用可能保留**。
5. **版本豁免不授权依赖脚本**;豁免存 `compatibility.json`,升级不继承授权,必须 `acceptRisk: true`。

**结论**:安装面的强制只有“版本兼容”这一项是自动的;**“代码做了什么”没有任何自动检查**——这正是 44 条安装前扫描器存在的理由。

### 3.5 数据面：身份与凭据是分开的两件事 `[DSH]`

- `dsh-credentials`:**让配置引用密钥名称**（如 `DEEPSEEK_API_KEY`）而把值留在配置之外;存按插件组织的凭据记录;界面可报“是否设置/来自哪里/能否写入”而**不暴露值**;空值视为不存在。
- `dsh-authorization`:**通过人引导的登录、输入码或问答获取凭据**;每次尝试只把 notice 与 prompt 发到发起它的界面;**只有新凭据已存储时才报 `authorized`**。它自己**不提供任何提供方的授权方法**。
- **浏览器与 HTTP 路由准入（DSH `0.2.3+` / `0.3.0` 新层）**：`dsh-client-connection@0.3.0-rc.4` 每个进程生成随机启动令牌并签发绑定 authority 的签名 cookie；`dsh-host-webserver@0.3.0-rc.4`（`lib/types/index.d.ts:48,80,111-112,268`）为所有 `webServer.register(...)` 路由与 fallback 引入原生 `auth?: 'anonymous' | 'required' | 'deny'`，**缺省即 `'required'`**，经 `webserver/authorize` 交由连接层核验 Peer，不再允许未声明路由裸奔于本机回环。
  - **跨版本陷阱**：仅在路由上写 `auth: "required"` 而 `package.json` 的 `engines.dsh` 仍允许 `<0.2.3`（或未声明），`0.2.2` 宿主会静默忽略 `auth` 字段导致依然暴露。
  - **四种合规迁移写法**（对齐注册表审核口径）：① `connection.requestRejection(req)`（缺失时 fail-closed 403，兼容 ≤0.2.2 与 0.2.3+/0.3.0）；② `connection.admit(req)`（`dsh-client-connection/lib/types/rpc.d.ts:186`，同时取 `PeerScope`）；③ `ctx.connection.fetch.register(...)`（仅插件前端 UI 内部接口）；④ `auth: "required"` + `engines.dsh: ">=0.2.3"`。手写 `Host`/`Origin` 或自建 token **不足以豁免**风险披露。
  - **生态暴露实测（`edb224dca`, 2026-12-19）**：`data/plugins/` 中仍有 **1,030 / 16,390（6.28%）** 条目携带目录人工核验的“HTTP 路由无 DSH 权限校验、浏览器任意网页可调用”风险披露。
- 远端边界:`dsh-api-gateway` 每次调用**必填 Peer**，从不提供默认 Peer;`dsh-api-remote-access` 在**参数解码与 lookup 解析之前**就询问策略;列表方法经 `allows()` **逐项过滤**。

数据面是三层里设计最完整的，且 `0.2.3+` / `0.3.0` 把「插件自定义 HTTP 路由」也纳入了宿主默认拒绝体系。

## 4. 生态在做什么

### 4.1 补文件面的洞 `[CAT]`

`DevilSpiderX/dsh-workspace-only-plugin`:**把任何沙箱模式下的文件访问限制在会话工作区内**,越界访问一律请用户裁决;每会话还能用 composer 旁档位把门禁放宽为“工作区外只读”或“完全放开”。

它存在的理由正是限制 3.1-①:**额外可写根不在官方策略词汇里**。这类插件是“在策略之上再套一层自己的策略”。

### 4.2 反向的样本:`dsh-workspace-folders` `[CAT]`

`Fleey/dsh-workspace-folders` 也加额外工作目录，但它的默认行为是:**对读写目录的 `write`/`edit` 默认免去沙箱提权确认**，终端命令仍会询问。

同一处接缝，一个往里收（更多裁决），一个往外放（跳过提权）。**这不是对错问题，而是同一个缺口的两种利用方式**——它说明“策略词汇缺失”既让收紧变难，也让放松变得极其容易。

> **补注(2026-10-31 回读源码)**:「免去提权」的实现是 `approval/request` 上的 **`allowed-once`**,不是永久授权。它要同时满足五条才作答:`callId` 命中被跟踪的调用、同一 agent、同一工具、`reason` 以 `escalate sandbox to danger-full-access:` 开头、规范化目标落在读写目录内且当前模式允许;其余一律 `next()` 交给下一个应答者。**因此它是「预批准一次提权」,不是「取消沙箱」**——这个区分写在新卡 [07](./07-beyond-sandbox.md)。

### 4.3 审批从“问人”变成“问模型” `[CAT]`

`IamNewHands/dsh-approval-gate` 的限制最值得读——**但原文的转述需要修正**。回读 v0.9.8 README/CHANGELOG 后,准确的失效方向是两条分开的规则:

> - **判定器不可用(第一次)** → **转人工**;失败原因(超时 / 上游报错 / 正文为空)写进审计与审批记录(v0.8.0 语义修正,此前是静默拒绝)。
> - **确认计数已满阈值的 `neutral` 操作 + 判定器不可用** → **直接按已完成的确认放行**(v0.8.2)。

也就是说:**它不是「判定器挂了就放行一切」,而是「你已人工确认过 N 次的同一操作,不再因为判定器抖动而反复问你」。** 这是本域**唯一一处带前提的 fail-open**:放行范围被缩到「已批准过的操作指纹」。同时它还提供了确定性硬拒(凭据外泄、系统路径销毁,判定模型无权推翻)、判定输入脱敏、判定模型候选链、带操作指纹的放行规则——**它自己知道纯模型判定不可靠,所以在外面套了一层确定性规则**。深度分析见新卡 [02](./02-approval-budget.md)。

`PerryLink/dsh-auto-review` 走另一条路:不做硬拒,而是把自己做成**可缺席的应答者**——只接管 `policy: ai` 的请求,其余 `next()`;`fallbackPolicy` 默认 `rejected`;审查者只读且限深;连续 3 次拒绝或最近 10 次里 6 次即熔断转交。见 [03](./03-second-model.md)。

### 4.4 工具级守卫:挂在 pipeline 上 `[CAT]`

`JayYuen666/dsh-danger-guard` 用 **`tools.guard` 谓词**按当前权限档位，对危险 shell 命令（跳过 git 钩子、灾难性 `rm`、下载即执行、重写 git 历史）与“写凭据路径”“没写过目标文件的首次编辑”逐条给放行/询问/拒绝，并把**成因与可行替代写法**交回模型。

`PerryLink/dsh-defend` 更宽:在 `agent/pre-step`、`tools/pre-execute`、`tools/post-execute` **三个接缝**检测提示词注入、越狱与密钥泄露，按 **allow/ask/block** 分层，附脱敏审计事件。

**这两种做法的差别值得记住**:guard 挂在 `tools.*`，只能管工具调用;defend 挂到 `agent/pre-step`，连**进模型的文本**都能看。想防注入，必须挂 pre-step;**挂 tools 层永远防不了“模型已经被说服”**。

### 4.5 安装前扫描:和官方 mandate 赛跑 `[CAT]`

`BotonJ/dsh-plugin-sentinel`:生命周期脚本、动态执行、凭据外传组合特征、patch 层风险;零依赖、**tar 包全程内存解析不落盘**。

它覆盖的四类，正好对应 3.4 里官方**没有自动检查**的那些:安装脚本、动态执行、凭据+网络组合、patch 越权。**安装前扫描器本质是在替官方补第 3.4 节那张表。**

### 4.6 网络面:网关 + 0.2.3+/0.3.0 路由准入 `[SRC-TARGET]`

`0QwQ0/dsh-ui-auth@6c5e87b4`（`src/index.ts:417,513-590`、`src/modern-gateway.ts:277,299,460-664`、`src/user-routes.ts:9,29`）将登录门覆盖 pages、`/api`、`/plugins` 与 WebSocket upgrade，PBKDF2-SHA256 + 每用户盐 + 按用户会话 KEK 加密私有 API Key，缺现代传输能力或未知流一律 fail-closed（503 / `socket.destroy()`）。

`GDWhisper/dsh-web-startup-auth` 更彻底:**替换 `dsh web` 启动器**以允许绑定 `0.0.0.0`。而在 `0.2.3+` / `0.3.0` 之后，入站自定义路由的基线防线已收归宿主 `webServer.register` 默认 `auth: 'required'`（见 §3.5），出站侧仍只能靠进程出口代理（[05](./05-network-gate.md)）。

### 4.7 个人常驻 Agent 催生的「读围栏 + 出站安全四件套」`[CARD]`

当 DSH 进入 24/7 个人数字代理人场景（[`view_personal_agent`](../../../_digested/view_personal_agent/README.md) ★★★ 源码审计），`workspace-write` **只拦写不拦读** 的跨平台断层直接暴露：`Fei-Craft/DS-Bot@7963e66a`、`MJ-CJM/DSH-Bot@4f08cf12`、`BotHarness/DeepSeekBot@b296cac7` 与 `modelflare-ai/AnyModelBot@06b05e26` 在 Windows / macOS / Docker Landlock 下均无法在 OS 层阻止 shell 读取宿主密钥或他 Bot 记忆，只有原生 Linux `bwrap --tmpfs <dataDir>` 补上了读围栏（`AnyModelBot` `src/agent/host.ts:1022-1121`，并用 `/proc` 进程树阻断子进程自批）。

围绕出站防越权，生态独立长出了超越传统“文件沙箱 + 命令正则”的**出站安全四件套**：

| 机制 | 代表样本（固定 commit） | 强制点与防线 |
|---|---|---|
| **原生 OS/宿主层 `SafetyGate`** | `ccch1mneyyy/dsh-Go@3b9fbbbb`（`SafetyGate.kt:8-350`） | 跑在 LLM/PRoot 之外；硬拒自身 App + 29 款金融 App + 密码/OTP 框；任务运行中禁止放宽规则 |
| **盲填凭据 Vault** | `BotHarness/DeepSeekBot@b296cac7`（`ask_secret` + `secret_http`/`secret_cli`）；外部纯开源蓝本 `n8n-io/nod@591788f6` | 凭据绝不进入 LLM 与沙箱，模型只持不透明句柄，代理注入并做响应掩码（nod 另加六元组支付绑定） |
| **信息流控制（IFC）+ 内存 `OnceGrant`** | `MJ-CJM/DSH-Bot@4f08cf12` | 会话污点追踪 + 精确内容一次性不可序列化 `OnceGrant`（5m TTL）+ 群外发人工审查 + TLA+ 规约 |
| **参数绑定 HMAC 审批票据 + 多说话人动态工具剪枝** | `nano-muse/nanoMuse@f7d77524`（`mcp_server.py:167-183`）· `roost-qq/dsh-roost@04af0822`（`src/host.js:9264-9274,9838-9843`） | `HMAC-SHA256(secret, canonical_json(args))[:32]` 杜绝 LLM 伪造 `confirmed: true`；每回合入站按 6 级说话人 `tools.restrict` 动态收缩并于 `finally` 恢复 |

## 5. 自指问题：安全插件自身的能力披露

`data/capabilities.json`(2026-09-24 静态扫描,至今仍是唯一来源)。按**插件名**归族后(正则见下,只用名字、不含描述,避免「安全」二字把整个生态吸进来):

| 族(名字正则) | 条目 | 有披露 | 读凭据 | 联网 | 动态执行 |
|---|---|---|---|---|---|
| 安装前扫描/审计 `audit\|scan\|sentinel\|precheck\|trust` | 40 | 22 | 5 | 12 | 3 |
| 注入/守卫 `guard\|defend\|shield\|inject` | 112 | 61 | 5 | 27 | 3 |
| 审批/判定 `approv\|permission\|permit\|auto-?review\|policy` | 45 | 29 | 4 | 12 | 4 |
| 认证网关 `auth\|login\|gateway\|sso\|oauth` | 69 | 43 | **17** | **38** | 1 |
| 远端接入 `remote\|mux\|tunnel\|ssh\|relay` | 115 | 56 | **20** | **42** | 6 |

> **口径修正**:本表此前引用的一组数(21 / 59 / 72 / 46 / 62)没有记录检索式,本轮**无法复现**,已按上表重算并写明正则。复现命令:`seen = 名字命中正则 且 capabilities.json 有该 URL 的行`;同一部件在**描述**里检索会得到大得多的分母(例:`approval` 184 条有披露),两种口径不能混用。

**两处必须点名**:

- **认证网关 43 个有披露的条目里,17 个自己读凭据、38 个联网**。这未必是错——网关本来就要验令牌——但它意味着:**你认为用来加强边界的那件东西，本身就在边界内部持有着你最敏感的能力。**
- **审批/判定族 29 个有披露的条目里 12 个联网**。一个判定器需要联网，说明它在把**待审内容**发到外部模型。这正是 `dsh-approval-gate` 要做“判定输入脱敏”的原因。

**这条不能用“所以它们不安全”来结论**——那是把披露当判决。正确的读法是:**边界内每多一个持有关键能力的组件，信任链就多一环，而这一环的可验证性目前等于它的自述。**

## 6. 标杆

**配额**:本卡只深读 **1 个主标杆 + 2 个对照**。其余 S/A 级样本见本域 [`README.md`](./README.md#本域研究对象主读单一归属)。

### 主标杆 · 官方 `dsh-sandbox-policy`(S 级)

| 必答项 | 内容 |
|---|---|
| **代表什么典型** | DSH 里**唯一有策略词汇**的强制维度;它的边界就是整个生态安全投入的边界 |
| **为什么选它** | 过 **G 已核**:优先级链(显式授权 > 会话 `sandbox/mode` 事件 > 部署默认)、`0.3.0-rc.4` 新增 `additionalWritableRoots`/`registerWritableRoot`、仍只覆盖文件写操作,全部核自 `0.3.0-rc.4` README 与类型 |
| **影响力多大** | 不靠被引,靠**覆盖**:所有文件工具、所有插件、所有子代理都在这条策略下 |
| **主要特点** | 权限状态是**日志事实**——切换是一条 append-only 事件,回放跨重启保留,两个会话永不共享;多可写根按活会话 effect 生命周期自动回收 |
| **代价 / 失效** | **网络与进程不在其词汇中**(`README.md:162`);**`workspace-write` 只拦写不拦读**(Windows ACL / macOS Seatbelt / Landlock 读未隔离,且 Windows 子进程忽略 `additionalWritableRoots`) |
| **证据级别** | `[SRC-DSH]`(`0.3.0-rc.4`)· 状态 `observed` |

### 对照 · `PerryLink/dsh-defend`(A 级,运行·注入)

- **过门**:**C 接缝 + D 零披露**;自述点名 `agent/pre-step`、`tools/pre-execute`、`tools/post-execute` 三条缝
- **影响力**:无可复核外部量(披露为空且能力边车无此条);**靠 C 进入**,是「挂哪条缝」这一课的最好样本
- **特点**:allow/ask/block 分层 + 脱敏审计事件 + `defend_report` 工具 + 危险删除命令门禁
- **代价**:只能按模式匹配;挂三条缝意味着它本身要读进模型的文本

### 对照 · `IamNewHands/dsh-approval-gate`(A 级,同时是 E 级反例)

- **过门**:**D 能力**(network/llm 等)+ **E 反面**:阈值已满 + 判定器不可用 → **自动放行**(前提是「已人工确认过 N 次的操作」)
- **影响力**:月下载 3,709(2026-09-30→10-29);D 可复核(能力披露);E 是本域**唯一一条带前提的 fail-open**
- **特点**:阈值后自动放行、确定性硬拒(凭据外泄/系统路径销毁,判定模型无权推翻)、判定输入脱敏、指纹级放行规则
- **代价**:fail-open(有前提);依赖指纹规则维护;自己也要联网问判定器
- **深读**:[02-approval-budget](./02-approval-budget.md)

### 补读 · 七张新卡把「旁支」升级成了主读 `[CAT]`

01 卡的旁支留档里,四个样本在本轮被立卡深读(不再是「B 级不立卡」):

| 原旁支 | 现在 | 理由 |
|---|---|---|
| `JayYuen666/dsh-danger-guard` | [04](./04-guard-vs-pump.md) | 过 **C 接缝**(`ctx.tools.guard`)+ **E**(同步守卫与异步审批的结构性冲突);是「守卫 vs 泵」唯一完整样本 |
| `PerryLink/dsh-permission-rules` | [05](./05-network-gate.md) | 它在沙箱词汇之外造了**进程出口代理**,是本域对「网络无强制」最完整的回应 |
| `DevilSpiderX/dsh-workspace-only-plugin` + `Fleey/dsh-workspace-folders` | [07](./07-beyond-sandbox.md) | **E 级同缝反向**:同一缺口的收紧与放松,只能人工认定 |
| `BotonJ/dsh-plugin-sentinel` | [08](./08-install-face.md) | 安装面「组合形状」判据;另有 `gating-hub` 作可逆性对照 |

**`defend` 与 `danger-guard` 的对照仍是全卡最实用的一课** `[CAT]`:guard 挂在 `tools.*`,只能管工具调用;defend 挂到 `agent/pre-step`,连**进模型的文本**都能看。**想防注入必须挂 pre-step,挂 tools 层永远防不了「模型已经被说服」。** 补充一句(见 [06](./06-injection-seam.md)):`pre-step` 的 reject **没有理由字段**,所以它能拦但**不能说清为什么**——「能拦 / 能解释 / 能协商」在 DSH 里分属不同接缝。

## 7. 体验

**人看到的**:这一域的体验几乎全是**打断**——审批卡片、登录页、配对码、扫描报告、越界裁决弹窗。而打断的**质量**决定了边界是否被绕过:

- 审批疲劳 → 用户开始无脑点同意 → `dsh-approval-gate` 用「额度折算」来缓解,代价是一处**带前提的** fail-open(见 [02](./02-approval-budget.md))
- 说明不清 → 用户不知道自己批准了什么 → 该插件特意用字段表(操作/路径/影响范围/命令/原因)替代一整段散文

**模型看到的**:

- 每个 agent 的运行时上下文里有 `sandbox:policy` 一段，官方特意写明它**不枚举已挂载的能力**,并要求模型“不要仅凭这条策略就拒绝修改,先尝试调用并遵循返回的拒绝与升权引导” `[DSH]`
- 子代理额外有一条:权限范围启动时固定、需要审批的操作自动拒绝、**不要重试被拒操作** `[DSH]`

**这构成一个微妙的设计权衡**:官方刻意让模型**先撞墙再学规矩**,理由是历史测量发现“直接告知限制”会导致模型干脆不尝试工具调用。**质量门禁与模型主动性在这里是对立的**——这条张力值得整个生态认真对待。

## 8. 评估清单

1. 它落在哪一层?安装面 / 运行面 / 数据面?
2. 强制点在哪?没有强制点的，是不是只是披露?
3. 出错时 fail-closed、fail-open,还是转人工?写清楚了吗?
4. 它保护的是**文件、网络、进程、凭据**中的哪一项?该维度在 DSH 里有原生策略词汇吗?
5. 它自己用不用它要防的能力?（读凭据 / 联网 / 动态执行）
6. 它挂在哪条缝上?`tools.*` 只能管工具调用,`agent/pre-step` 才能看到进模型的文本。
7. 拒绝时给出的说明,能否让用户真正判断“我在批准什么”?
8. 它绕开了官方哪条限制?这个绕法是补强还是放松(toggle 默认值就是答案)?

## 9. 能搬走的东西:先判断「这条路有没有强制点」,再决定做不做

> 这一节是**设计借法**。01 卡的用途不是介绍三层,而是给你一把**判断尺**:任何「我要做点安全的事」的想法,先过这把尺,能省掉大量注定无效的实现。

### 9.1 四问判定尺(照抄,30 秒出结论)

对任何一个安全想法,依次问:

| # | 问题 | 如果答案是「否」 |
|---|---|---|
| 1 | 我想防的后果是**不可逆**的吗? | 那就不该用 `deny`。提示、报告、打分都是合理选择,别做成强制 |
| 2 | 这个维度在 DSH 里有**原生策略词汇**吗? | 没有的话,你只能覆盖**子集**;先写清「我不覆盖谁」再动手 |
| 3 | 我的**强制点**能一句话说出来吗?(哪条缝、哪个函数) | 说不出来 = 你只有披露,没有策略。**披露 ≠ 策略 ≠ 强制 ≠ 判决** |
| 4 | 撤掉我之后,系统会**变松**还是只是**变吵**? | 只是变吵 → 你在做体验优化,不是安全边界。**别用安全的语气讲体验的事** |

**这把尺的用处是筛掉「看起来像安全,实际是体验」的项目**——本域一半以上的样本落在「体验优化」那一侧(auto-review、额度折算、诊断报告),它们有价值,但价值不在「挡住灾难」。

### 9.2 三层各自的「能力上限」表(选层用)

| 层 | 你能做到 | 你**永远做不到** | 判据 |
|---|---|---|---|
| **安装面** | 装前看形状、装后能回滚 | 判定插件的真实行为 | 可逆性,不是预测 |
| **运行面** | 文件边界(沙箱)、审批、工具级否决 | 网络与进程的强制(无词汇) | 强制点是否在同一条缝上 |
| **数据面** | 出口代理、HTTP 网关、凭据隔离 | 覆盖宿主自身的请求 | 谁在发起 |

**这张表最实用的一行是第二层第三列**:官方明说沙箱模式**只覆盖文件操作**,网络与进程不在其词汇中。**这意味着任何「运行面的网络防护」都只能是网格式的子集覆盖**——知道这一点,你就不会去做一个声称「全面防外传」的插件。

### 9.3 「披露率」这个数怎么用(而不是怎么引用)

`capabilities.json` 仍冻结在 2026-09-24 静态扫描；随目录扩至 16,390 条（`edb224dca`），其覆盖率已从 47.5% 稀释至 **22.7%（3,724 / 16,390）**，同时注册表另行沉淀了 **1,030 条（6.28%）** 人工核验的 HTTP 无鉴权路由风险披露。这些数字的正确用法不是感慨“生态不透明”，而是:

- **当你要选一个依赖时**:披露为空 ≠ 零能力。它可能是没扫描到,也可能是真没有。**空披露只能当「未知」处理**——这条是本域准入门里「D 零披露也算」的来源。
- **当你要发布时**:披露是你的**自证材料**。一个声称保护边界、却读凭据/联网/动态执行而不自陈的插件,在本域是**一票否决**。反过来说,**主动披露是加分项**,因为它让别人能复核你。

### 9.4 一篇 README 的「安全三段」(可照抄的结构)

如果你在写一个安全插件,README 里必须有这三段,缺一段就会被本域判为「未完成设计」:

```markdown
## 它在哪里拒绝
<点名接缝 + 一句话:什么条件下拒绝/询问>

## 它不覆盖什么
<逐条:哪一类输入/哪个进程/哪种模式,加一句为什么>

## 它自己用了什么
<读凭据?联网?起子进程?动态执行?若用了,为什么必须用>
```

**这三段的作用是让读者能「证伪你」**。没有第一段,读者不知道你是否真有强制点;没有第二段,读者会高估你的覆盖;没有第三段,读者无法判断你是不是新的风险源。

> 本域做得最好的三个样本(04、05、08)恰好都写了这三段,而它们也是本域最值得抄的三个。

## 10. 开放问题

- [ ] `[OPEN]` 沙箱只覆盖文件写、不覆盖读与网络/进程，是分阶段实现还是设计立场?跨平台读围栏（Windows/macOS/Docker Landlock）能否在 `dsh-sandbox-local` 补齐?
- [x] ~~`[OPEN]` 每会话单工作区根是简化还是原则?~~ → **`0.3.0-rc.4` 已新增 `additionalWritableRoots` / `registerWritableRoot` / `dsh-sandbox-policy-git`**（但 Windows 子进程忽略额外根、运行时授权不持久化）。
- [ ] `[OPEN]` 安装面“不核实对话中的批准”是刻意的边界(服务不做意图验证)还是缺口?谁能补这一环?
- [ ] `[OPEN]` 1,030 条（6.28%）HTTP 无鉴权披露插件中，有多少会迁移到 `0.2.3+` `auth: "required"` + `engines.dsh >= 0.2.3` 或 `requestRejection`?
- [ ] `[OPEN]` 个人 Agent 出站四件套（盲填 Vault / IFC+`OnceGrant` / HMAC 参数票据 / OS `SafetyGate`）哪些会沉淀为 DSH 官方原语?

---

## 证据与边界

> 核对时点 2026-12-19；宿主固定 `@deepseek-ai/dsh@0.3.0-rc.4`（388 个 `@deepseek-ai/*` 包）；名单固定 `edb224dca`（16,390 条）。

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| 审批是 `approval/request` waterfall，可 allow/ask/deny 或 `next()` | `[SRC-DSH]` | `dsh-user-approval/lib/types/types.d.ts:81` | 只证明接缝与返回类型 |
| 工具前有 `tools/pre-execute`，之后还有在审批后执行的单调 `guard` | `[SRC-DSH]` | `dsh-tools/lib/types/events.d.ts:17`、`index.d.ts:257-260` | 两条接缝表达力不同 |
| 沙箱策略在 `0.3.0-rc.4` 新增 `additionalWritableRoots` 与 `registerWritableRoot`，但仍仅限文件效果、无网络/进程词汇，且 Windows/macOS/Landlock 不拦读 | `[SRC-DSH]` | `dsh-sandbox-policy/README.md:49,57,162`、`lib/types/index.d.ts:58,81,125`；`dsh-sandbox-local/README.md`；`dsh-sandbox-windows-acl/README.md` | Windows 子进程忽略额外可写根；运行时注册不持久化 |
| `0.2.3+`/`0.3.0` `webServer.register` 默认 `auth: 'required'`，另提供 `connection.admit(req)` 与 `connection.fetch.register`；目录 1,030/16,390（6.28%）带无鉴权披露，`capabilities.json` 覆盖 22.7% | `[SRC-DSH]`+`[CAT]` | `dsh-host-webserver/lib/types/index.d.ts:48,80,111-112,268`；`dsh-client-connection/lib/types/rpc.d.ts:186`；`site/guides-content.mjs:870-908`；`edb224dca` 实测 | 仅写 `auth:"required"` 但 `engines.dsh` 允许 `<0.2.3` 在旧宿主无效 |
| `0QwQ0/dsh-ui-auth@6c5e87b4` 实现 PBKDF2 加密私有 Key 与现代网关 503/`socket.destroy()` fail-closed | `[SRC-TARGET]` | `src/index.ts:417,513-590`、`src/modern-gateway.ts:277,299,460-664`、`src/user-routes.ts:9,29` | 仅限该 commit 实现，未跑全量端到端压测 |
| 读围栏断层与个人 Agent 出站四件套（`SafetyGate`/盲填 Vault/IFC+`OnceGrant`/HMAC 票据+说话人剪枝） | `[CARD]` | `_digested/view_personal_agent/` ★★★ 源码卡（`AnyModelBot@06b05e26`、`dsh-Go@3b9fbbbb`、`DeepSeekBot@b296cac7`、`DSH-Bot@4f08cf12`、`nanoMuse@f7d77524`、`dsh-roost@04af0822`、`n8n-io/nod@591788f6`） | 多数高星个人 Agent 独立分发未入注册表，跨宿主移植成本高 |
| “信任分层 = 安装面/运行面/数据面监管链” | `[OBS]` | 本章归纳 | 经验框架；层间顺序需按部署威胁模型定 |

**未验证**：`0.3.0-rc.4` 下 `dsh-sandbox-windows-acl` 的真实 Win32 实机抗绕过表现、以及 1,030 条未鉴权插件的迁移收敛速率，均 `[OPEN]`。
