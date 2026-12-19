---
title: "三笔税的机制谱"
domain: agent-coordination
kind: playbook
positioning: "九家协作样本在三笔税上各选了什么机制，以及 §5.5 的三张可落地配方。"
takeaway: "配方 A/B/C：状态归属、冲突裁决（含 epoch）、失败收敛的三层。"
read_when: "要动手写协作机制；或要比较两种协作实现的失效条件。"
status: observed
updated: 2026-12-19
---
# 02 · 三笔税的机制谱：状态归谁、冲突谁裁、崩了谁收敛

> **状态**:`observed` · **基线**:DSH `0.3.0-rc.4`（388 包）· 名单 @ `edb224dca`（Sync 0009，16,390 条，2026-12-19）· **样本**:18 张协作样本 + 5 类主动式/治理延伸参照（见 [样本百科](../encyclopedia.md)）
> **一句话**:同一笔税，生态里存在**互不兼容的几种交法**。看懂一个协作插件,只要问它三句话:权威状态写在哪张纸上、冲突靠什么裁决、崩溃后靠什么收敛。

## 1. 命题

> 协作插件的差异不在功能清单,而在**为三笔税各选了一种机制**。机制一旦选定,它的失效条件就被写死了——不是实现不够仔细,是那种机制本身的上限。

可证伪点:若存在一个插件,在**不选任何机制**（不持状态、不裁决、不收敛）的情况下仍能稳定协作,命题不成立。

## 2. 杠杆点

| 税 | 可选机制 | 阶梯级 |
|---|---|---|
| **状态归属** | 会话日志 / 磁盘自有真相源 / 宿主 storageDomain / 独立 broker | 4(policy)+5(backend) |
| **冲突裁决** | 不做（共享 checkout）/ 建议性写范围 / 租约 / CAS / 三路合并 / 独立检出目录 | 4(policy)+5(backend) |
| **失败收敛** | 不收敛 / 人工改派 / 对账器 / 心跳+租约过期 / 不可变快照重跑 / 链路自愈 | 4–6 |

## 3. 机制：三笔税各自的谱

### 3.1 第一笔 · 状态归属：权威写在哪张纸上 `[OBS]`

这是三笔税里分化最彻底的一笔。**九家样本用了五种互不相同的答案**：

| 机制 | 权威在哪 | 代表 | 它换来了什么 | 它付出的代价 |
|---|---|---|---|---|
| 宿主日志派生 | 会话事件流 | 官方 `dsh-agent-team`（`0.3.0-rc.4` 毕业，仅存 `team/task` 与 `team/mode`，弃历史 roster/mailbox 投影） | 只凭日志即可重建,重放安全 | 单进程;跨进程读不到 |
| 磁盘自有真相源 / 独立账本 | `<workspace>/.<plugin>/*.json` 或 `$DSH_HOME/odai/*.jsonl` | `NanmiCoder/dsh-agent-teams`（`team.json`）、`Mlte0907/dsh-teams-x`、`orziz/odai`（`0o600`+`fsyncSync` JSONL 证据账本） | 面板直读、卸载后旧 DSH 会话仍可读（`odai`） | 绕过宿主日志，跨进程须自带文件锁（`0.3.0-rc.4` `withFileLock` 无 `fsync`） |
| 宿主存储域 / 本地 SQLite | `ctx.storageDomain` 或 `node:sqlite` | `limuyang2/agent-team`（5 表）、`toolclub/dsh-agent-team-gui`（8 表）、`shengsheng90/DSH-taskboard`（11 表 + 唯一部分索引） | 有明确 schema、支持 CAS 与人验收闸（`requireHuman`） | SQLite 缺 `busy_timeout` 跨进程 0 ms 报错（`DSH-taskboard`）；Proactive D2 读 `orchestrator.sqlite` 私有表易随上游漂移 |
| 独立 broker | 进程外的中继/端口 | `Noelune/dsh-agent-relay`(HMAC broker)、`zbzbhs/dsh-remote-agent`(WS + relay) | 真跨进程 | 多一个常驻进程与一套认证 |
| 文件总线 | 同步盘上的目录 | `IKEASven69/dsh-takeover`(`~/.handoff/`) | 零基础设施 | 没有实时性,冲突由同步盘决定 |

**最值得记的一条反例**:`NanmiCoder/dsh-agent-teams` 的 `docs/usage.md` 明写数据链路是「工具执行 → **磁盘状态（真相源）** → host 快照路由 → 浮层 1s 轮询渲染;会话日志同时写入 `agent-teams/*` 事件（审计/重放/复盘）」。**会话日志被降级为审计,磁盘升级为真相源。** 而它的锁是进程内 promise 链(`src/state.ts:59-88`),于是「多进程同时操作同一团队不保证一致」不是遗漏,而是这个选择的必然结果——**换掉真相源,就换掉了并发模型**。

> **洞察**:官方设计是「持久日志、派生状态」,即日志权威、状态可重算。凡是把真相源搬到磁盘的插件,都在**用可观察性换并发安全**。

### 3.2 第二笔 · 冲突裁决：六种交法,只有一种真的拦住了写 `[OBS]`

| 裁决机制 | 谁拦住写 | 代表 | 失效条件 |
|---|---|---|---|
| 不裁决 | 没人 | 官方 Team、`agent-teams`、`team-gui`、`dsh_workflow`、`eteams` | 后写覆盖先写,无人察觉 |
| 建议性写范围 | 提示词 | 官方 `dsh-agent-team`（`0.3.0-rc.4` `writeScopes` 仍仅告警：「Warnings never block operations」，`README.md:77,196`） | Bash/formatter 绕过 |
| 完成时审计 | 事后的 | `NanmiCoder/dsh-agent-teams`（`changedPaths` 审计）、`orziz/odai`（不可变 SHA-256 证据快照审 diff/test 时序） | 发现得了,拦不住已发生的坏写 |
| **结构性工具掩码 + 服务端拦截** | **`tools/pre-execute` deny / `tools.guard` / preset 工具分裂** | **`Nwflower/dsh-file-claim`**（`pre-execute` deny）、`Jon-Gaara/dsh-agent-orchestrator`（Router 零执行工具 `[DOC]`）、`odai`（child 锁 8 只读工具） | 文件级仅覆盖内置写工具、shell 解析失败 fail-open；无写路径 epoch/fencing |
| CAS / 单机文件写锁 | 陈旧写入被拒 / 单机互斥 | 官方 `dsh-agent-team`（`expectedRevision` → `TEAM_TASK_STALE_REVISION`）、`DSH-taskboard`（SQLite `expected_version` + 独占开发上下文）、`dsh-atomic-write`（`withFileLock`） | 任务板 CAS 不护文件；`withFileLock` 无 `fsync`、限单机单 PID 命名空间、非写路径 fencing |
| 独立检出目录 | 物理隔离 | `worktree`(45 条样本) | 合并仍是人的活 |

**`Nwflower/dsh-file-claim` 是全生态唯一在文件写入路径上真拦住写的样本**——它注册 `ctx.on('tools/pre-execute')` 返回 `{kind:'deny'}`(`index.mjs:577-585`),认领存为与被保护文件同目录的边车 `<目标>.dshclaim`。稀缺性可复核: 命中 **很少**。

但它**不是带 fencing 的强租约**,这一点比它做了什么更值得写:边车字段只有 `startedAt`/`lastSeenAt`/`pid`,**没有 epoch/generation**。被接管时原主的 `sync` 只刷新「自己还持有的边车」,`mine=[]` 时**不报错**——原主静默失锁,只能靠下一次写入被守卫拒绝才发现。**“锁”在这里的含义是“别人写你会被拦”,不是“你知道自己还拿着锁”。**

### 3.3 第三笔 · 失败收敛：从「人收拾」到「对账器」

| 机制 | 怎么发现 | 代表 | 收敛到什么 |
|---|---|---|---|
| 不收敛 | — | `agent-team`(无任务超时/看门狗)、`dsh_workflow`(进程重启活跃 run 丢失) | 停在原处 |
| 人工改派 | Lead 看见 | 官方 Team(「No automatic ownership release」) | Lead 手动重派 |
| 停驻 + 一次性冷恢复 | 进程内观测 | `agent-teams`(`parkedAttempts`) | 本进程没见过的 open attempt 才重试 |
| 对账器轮询 | 定时扫 | `teams-x`(60s 对账回收搁浅任务、5min 判 orphan 回池) | 任务回池 |
| 租约过期 | wall clock | `file-claim`(stale 2h,pid 判活即刻清孤儿) | 他人接管 |
| 不可变快照重跑 | 内容键 | `dsh_workflow`(`.dsh/workflow-runs/<runId>/` + `results/<cacheKey>`) | 整体重跑并回放缓存 |
| 链路自愈 | 心跳 | `remote-agent`(15s 心跳 / 45s 超时 / 退避 1s→30s) | 副机本地继续,重连后续传 |

**`dsh_workflow` 的“可恢复”需要被准确表述**:它不是断点续跑,而是**从不可变胶囊快照整体重跑 + 按内容键回放已有结果**。这两者在故障语义上完全不同——前者能保住“跑到一半的副作用”,后者只能保住“已经算出来的答案”。

**`remote-agent` 贡献了本域最有价值的一条失败语义**:它的 `agent-false-success.test.js` 记录了一个真实缺陷——DSH 的 `kick()` 是 `try { while (await this.turn()) } catch (_error) {}`,**turn 内的错误被完全吞掉,只通过 `agent/error` 事件暴露**;而它的完成判据当时是 `ok = !timedOut && !aborted`,没看这个事件,于是「TRANSPORT 错误 + 成品 0 项」被标成 `completed`。作者的判断比缺陷本身更值得抄:「报错至少知道要重试;'假成功'会让人以为事情做完了」。

## 4. 三笔税的联合分布：九家各选了什么

| 样本 | 状态归属 | 冲突裁决 | 失败收敛 | 组合结论 |
|---|---|---|---|---|
| 官方 `dsh-agent-team`（`0.3.0-rc.4`） | 会话日志派生（仅 task/mode） | 建议性写范围 | 人工改派 | 元数据硬、工作区软，与 subagent 合流 |
| `NanmiCoder/dsh-agent-teams` | 磁盘 `team.json` | 完成时审计 | 停驻 + 冷恢复 | 用可观察性换并发安全（0.1.30 仍进程内锁） |
| `Mlte0907/dsh-teams-x` | 磁盘 `.teams-x/` | 完成时审计 | 对账器 | 同上,粒度更粗（0.2.0 发布物无跨进程锁） |
| `toolclub/dsh-agent-team-gui` | 宿主 storageDomain | 无 | 不收敛(重启全 interrupted) | 持久运行记录 ≠ 可恢复（0.1.5 peer 阻断） |
| `limuyang2/agent-team` | 宿主 storageDomain | 无(`leases` 表是空的) | 启动恢复 + 重投 | schema 里有,代码里没有 |
| `omdsh-dev/dsh_workflow` | 不可变胶囊快照 | 无 | 快照重跑 | 可恢复的是**答案**不是**状态**（0.2.x/0.3.0-rc.4 只读 fail-closed） |
| `Nwflower/dsh-file-claim` | 工作区边车 | **服务端 deny** | 租约过期 + pid 判活 | 唯一真裁决,但无 fencing |
| `Chinesezjc/dsh-interconnect` | 对端实例的会话 inbox | 不适用 | 无幂等、无离线队列（0.17.0 增配对/self） | 传输可靠 ≠ 语义可靠 |
| `zbzbhs/dsh-remote-agent` | 副机本地 DSH | 不适用 | 心跳 + 断点续传 | 工作与链路解耦 |
| 参照：`DSH-taskboard` / `odai` | SQLite（无 `busy_timeout`）/ 独立 `fsync` JSONL | 独占分支索引 + `requireHuman` / 8 只读工具 + 证据 digest | 孤儿 claim 人工接管 / `odai` 路由回退 | 把「验收权与证据」做成硬门槛，但跨进程/跟版各留新债 |
| 参照：`Proactive/Superagent` · `dsh-agent-orchestrator` · `dsh-superagent-ptc` | `orchestrator.sqlite` 工单 / 独立 Worker 会话 / 原生 Goal+Teams | Router 零执行工具硬分裂 `[DOC]` / Mandate 有界委派 `[DOC]` | Watchdog 取消静默 Worker + 报告重试 / `SnapshotProof` `[DOC]` | 外部事件工单范式；与聊天内派生子代理本质不同，Q5/Q6 缺口仍待 L1/L2 实证 |

**这张表读出来的一句话**:本文对照的九家里,没有任何一个样本在三笔税上都交得漂亮。**交得最狠的一笔,往往就是它其余两笔最弱的地方**——`file-claim` 把冲突裁决做到服务端拦截,代价是它根本没有成员模型;`agent-team` 把成员异构做到极致,代价是依赖图、租约、文件裁决三样都空着。

## 5. 标杆

**配额**:本卡深读 **2 个**机制标杆——各代表一笔税的极限交法。

### 标杆 A · `Nwflower/dsh-file-claim`(第二笔税的极限:真拦截)

| 必答项 | 内容 |
|---|---|
| **代表什么典型** | 边界 2 的**冲突裁决**这一笔税,以及「只有服务端 deny 才算裁决」这条判断 |
| **为什么选它** | 过 **F**（同类机制少见，人工判断）+ **C**(具名接缝 `tools/pre-execute`)+ **G**(机制已核,见下) |
| **影响力多大** | 星标 7、**npm 1,064 次/月**(实时采样 2026-10-31;catalog 2026-08-19 快照为 6★)——**影响力小,不可替代性高**。它是唯一把「写权」做成机制的样本 |
| **主要特点** | ① 认领与被保护文件同目录(边车),不建中央注册表 ② `tools/pre-execute` 返回 `deny`,仅覆盖 `write`/`edit`/`bash`/`pwsh`,shell 解析失败 fail-open ③ 心跳 = `agent/created`/`agent/status` 事件 + 10min 兜底定时器 ④ 冲突三条出路:活跃(force 也拒)、stale(提示接管)、孤儿(就地清扫) ⑤ 真正冲突时走 pending 三路合并(git merge-file),冲突标记直接写进工作树 |
| **代价 / 失效** | **无 fencing token** → 原主静默失锁;pid 是宿主进程粒度,同进程内死掉的会话不会被孤儿探测命中;**宿主重启后所有认领被当孤儿清**;NFS/多机远端活会话会被立即误清;guard 是 check-then-act,存在竞态;工具面外全是君子协定 |
| **证据级别** | `[OBS]` 源码全部读过(`claim.mjs` / `index.mjs`);`inject` 只有 `['tools']`,无 fs 钩子、无 `ctx.provide` |

### 标杆 B · `omdsh-dev/dsh_workflow`(第三笔税的极限:快照重跑)

| 必答项 | 内容 |
|---|---|
| **代表什么典型** | 边界 1(同进程父子)的**失败收敛**,以及「没有 DAG 也能编排」这条路 |
| **为什么选它** | 过 **C**(服务键 `dynamicWorkflows`,自报接缝)+ **D**(6 项能力披露)+ **G**(机制已核) |
| **影响力多大** | 星标 **153**(实时,2026-10-31),catalog 内 82(2026-08-19);`workflow` 类。两个半月涨了 1.9 倍——**本域里增长最快的非头部样本** |
| **主要特点** | ① **没有 DAG/step/node/edge**,JS 的 `run(wf,args)` 控制流就是编排,每个 `runAgent` = 一个新的 DSH 子代理 ② 治理三层:静态正则 13 类禁用 + QuickJS/WASM 独立堆双保险;胶囊字段精确白名单;三级信任 ③ 部署级共享并发信号量与 token 开工前预留后对账 ④ 明说不替换原生 `ctx.workflows` |
| **代价 / 失效** | 「可恢复」= 从不可变快照**整体重跑** + 内容键缓存回放,不是断点续跑;进程重启后活跃 run 丢失;`minDshVersion` 只存不比较;多进程共用绝对 runDirectory 无锁 |
| **证据级别** | `[OBS]` 源码读过(`engine.ts` / `store.ts` / `service.ts`);`[doc]` README 与 `KODAX_PARITY.md` |

## 5.5 实现配方：三笔税各自的最优交法(可直接落地)

前面是「有哪些交法」,这一节是「选哪一种、按什么顺序写」。每条配方都给出**在 DSH 上用什么接缝、必须补什么、不补会怎样**。

### 配方 A · 状态归属:会话日志权威 + 盘上视图(不是反过来)

```text
权威:会话事件流(宿主已持久化、可重放)
      └─ 派生:磁盘 <ws>/.<plugin>/<teamId>/state.json  ← 只读视图,给面板与跨会话查询用
锁    :单写者。同一 workspace 只允许一个宿主进程持有写权(用 workspace 级独占文件,不是进程内 promise)
```

**为什么这么选**:官方 `dsh-agent-team`（`0.3.0-rc.4` 已毕业）坚持「持久日志、派生状态」——日志权威才换来重放与单进程并发安全。生态里把磁盘升成真相源的样本都要自己解决并发：`agent-teams` 只有进程内 promise 链，多进程即覆盖写（R4a）；`teams-x` 跨进程文件锁仅在未发布的 v0.3+ 源码，npm 0.2.0 同样丢更新（R4b/R5）。

**如果你偏要磁盘权威**(为了面板直读、为了不与会话日志耦合),那你必须同时做四件事,少一件都会出事:

1. **单机跨进程写锁**：直接复用 `0.3.0-rc.4` 内置 `@deepseek-ai/dsh-atomic-write` 的 **`withFileLock`**（`lib/index.js:207`，创建 `<file>.lock` `wx` 写 `<pid>\n`，经 `ESRCH` 判活与 `.takeover-<hash>` 安全接管，超时抛 `FILE_LOCK_TIMEOUT`），取代进程内 promise 链——**并显式认领其两条边界**：不调用 `fsync`（崩溃可能回滚 rename，`README.md:124`），且只对单机单 PID 命名空间成立（NFS/多容器共享卷会误接管，`README.md:127`）；
2. **整文件原子替换**：`writeFileAtomic`（`tmp` `wx` + `rename`）只保证「不出现半截文件」，不保证「不丢更新」；若要崩溃级持久（如 `odai` 证据账本），必须自行 `fsyncSync` + 短写 `ftruncate` 回滚；
3. **若换 SQLite 权威**：必须显式设 `PRAGMA busy_timeout`，否则会像 `DSH-taskboard` 一样在跨进程 `BEGIN IMMEDIATE` 时 0 ms 报错 `database is locked`；
4. **不要声称多机多进程安全**。把做不到的边界写出来，比假装有分布式锁更可信。

### 配方 B · 冲突裁决:建议 → 审计 → 拦截,三段都要有对应产物

```text
第 1 段 建议 : 在任务/成员上声明 writeScopes。它只产生 warning,永不阻断。目的是让人和模型「先谈」
第 2 段 审计 : 任务完成时比 changedPaths 与 writeScopes,越界报警或打回。事后,但便宜
第 3 段 拦截 : ctx.on('tools/pre-execute') → 命中他人认领则返回 { kind: 'deny', ... }
              只对真正会写的工具挂:write / edit / bash / pwsh
              必须显式列出:哪些写路径不在你的钩子覆盖面内(shell 拼接、格式化器、外部写入)
```

**为什么必须是三段而不是一段**:第 1 段给模型一个不改错的机会(零成本);第 2 段保证事后可追;第 3 段才是兜底。只有第 3 段的设计会因为 `deny` 太硬而误伤(比如 `bash` 里的只读命令)。

**拦截段必须自带 fencing**,这是 `file-claim` 的未完成项。最小实现:

```text
认领边车 { path, holder, epoch, startedAt, lastSeenAt, pid }
取得 : epoch = 现存最大 epoch + 1;写边车(原子替换)
续租 : 心跳时**带自己的 epoch 去写**;写入失败/发现 epoch 变大 → 立即停止写并上报「我已失锁」
守卫 : 拦写时比对 epoch。epoch 不匹配 → deny,并告知当前持有者
```

差别在于:**没有 epoch,被接管的原主要等到下一次写入被拒才知道自己输了**(`file-claim` 就是这样);**有 epoch,原主在续租那一刻就知道**,能主动收敛。

### 配方 C · 失败收敛:判据 → 检测 → 动作,三层分开写

```text
判据(最重要):ok = 未超时 && 未中断 && !hadError
              hadError 来自监听 agent/error
              绝不用「没超时」当成功(D: dsh-remote-agent 的 agent-false-success)

检测:三档并存,各管一段
      ① 事件驱动:idle / created / status 边沿 —— 毫秒级,最省
      ② 对账器:定时扫盘,回收搁浅任务 —— 分钟级,兜网络与进程边界
      ③ TTL 兜底:wall-clock 过期 —— 小时级,兜一切漏网

动作:回池(可重试)/ 冷恢复(用保留的 childId 续聊)/ 交人(升级为一等公民)
```

**为什么三层都要有**:事件驱动最灵但跨不过进程边界;对账器能跨边界但有延迟;TTL 兜一切但会误杀长任务。`teams-x` 只做①+② 所以明写「无心跳、无硬超时」;**只做③就会误杀**(`dsh-expert-mode` 的 `stale > 300s → ready` 没有存活探测,跑得久的专家会被当崩溃回滚)。

**「交人」要当一等公民而不是异常**:`dsh-takeover` 在投递失败时把同一份指令复制到剪贴板 + 原因横幅。人是最可靠的后备,前提是你给了他足够的信息去做决定。

### 三笔税的依赖顺序(别搞反)

```
先定状态归属 ──→ 再定冲突裁决 ──→ 最后定失败收敛
```

理由:**裁决要有认领记录可依,收敛要有状态可回**。反过来做——先写一个漂亮的崩溃恢复,再发现状态存在两个地方——你会把恢复逻辑重写一遍。生态里 `agent-team` 就是这个顺序反了的结果:schema 先写了 `leases` 与 `dependencyIds`,代码却从没跟上,留下两张空表。

## 6. 体验

**人看到的**:三笔税在人这一侧几乎不可见,只在出事时暴露成不同形状——

- 状态归属选错 → 面板显示的和 agent 记忆的**不一样**(`agent-teams` 明写活动面板「读磁盘真相,与会话日志事件流相互独立」)
- 冲突裁决选错 → 文件被改坏,但没有一个人收到过提示
- 失败收敛选错 → 任务永远停在 `in_progress`,界面看起来一切正常

**模型看到的**:模型**看不到三笔税中的任何一笔**。它只看到工具返回值:

- 抢不到文件时看到一句 `认领失败：… 正被活跃会话占用`
- 消息没送到时看到**什么都没发生**
- 自己的 attempt 被废弃时,`agent-teams` 会在下一次 step 准入时把过期邮件丢弃——但模型只知道自己没收到邮件

> **这就是本域最不对称的地方**:三笔税全是给**宿主**交的,模型侧只承担「发现自己被拒」这一层。因此模型能配合的设计必须**把裁决结果做成工具返回值**,而 `file-claim` 的 `pre-execute` deny 恰好就是。

## 7. 失败模式

| 失败 | 表现 | 根因 | 具名条件 |
|---|---|---|---|
| 第二真相源失步 | 面板与模型记忆不一致 | 磁盘做真相源,会话日志降级为审计 | 任何多进程写同一状态目录(`second-process-lost-update`) |
| 丢失更新 | 后写覆盖先写 | 进程内锁 + 整文件 rename 写 | `agent-teams` / `file-claim` 的 `tmp+rename` 都只保证「不出现半截文件」 |
| 静默失锁 | 原主以为还持有 | 租约无 epoch/fencing | `file-claim` 被接管后原主 `mine=[]` |
| owner 永占 | 任务停在 in_progress | 模型忘调 `update_task` 即进入 parked | `parked-attempt-orphan`(`agent-teams`) |
| 空表 | schema 有租约/依赖,代码没有 | 设计先落地、实现未跟上 | `limuyang2/agent-team`:`leases` 表无代码、`dependencyIds` 硬写 `[]` |
| 假成功 | completed 但零产出 | 完成判据只看超时/中断 | `remote-agent` 的 `agent-false-success` |
| 重启归零 | 在跑的全 interrupted | 无执行级检查点 | `team-gui`(明说无自动续跑)、`dsh_workflow`(活跃 run 丢失) |
| 重复投递 | 同一条消息被处理两次 | 无消息级幂等 | `dsh-interconnect`(`reqId` 仅关联)、`teams-x`(无 message-id 幂等) |

## 8. 评估清单

1. **权威状态写在哪张纸上?** 会话日志、磁盘、storageDomain、broker、同步盘——五选一,说清“另一份是审计还是真相”。
2. **它的锁是哪种锁?** 进程内 / 文件锁 / 租约 / CAS / 检出目录。有没有 **fencing token（epoch）**?没有的话,它能保证什么、不能保证什么?
3. **冲突被拦在哪个位置?** 提示词、工具返回、`pre-execute` deny、还是物理隔离。只有后两者能阻止写入。
4. **崩溃后靠什么收敛?** 心跳、对账器、租约过期、快照重跑,还是人的手动操作。
5. **“可恢复”具体恢复的是什么?** 状态(断点)还是答案(缓存)?两者在副作用上完全不同。
6. **完成判据是自述还是证据?** 自述的判据一定会在某个版本上产出假成功。
7. **消息有没有幂等键?** 没有幂等的重试通道,重投就是重复执行。
8. **进程重启会发生什么?** 若答案是「全部 interrupted」,那它就只是有持久记录,不是可恢复。

## 9. 开放问题

- [ ] `[OPEN]` 磁盘自有真相源 vs 宿主日志派生:哪一个是长期正解?前者换来面板可观测性,后者换来重放与并发安全,目前没有插件同时拿到两者。
- [ ] `[OPEN]` **Q6（写路径 fencing / epoch）**：截至 `edb224dca` + `0.3.0-rc.4`，`dsh-atomic-write` 的 `withFileLock` 补齐了单机文件读改写互斥（无 `fsync`），`dsh-agent-team` / `DSH-taskboard` 的 CAS 仅护任务元数据，工具写路径（`tools/pre-execute`）上仍无带单调 epoch 的实证样本（`07-file-claim` 仍无 epoch）。
- [ ] `[OPEN]` **Q5（离线队列与幂等）**：截至 `edb224dca` + `0.3.0-rc.4`，原生 `dsh-schedule.submit` 忙即拒 `SOURCE_TASK_BUSY` 不排队，`08-interconnect@0.17.0` 仍无队列/幂等（联邦 Draft 0.1 未实现），`13-agent-relay` 0.6–0.8 未发 npm；`Jon-Gaara/dsh-agent-orchestrator` 的报告投递重试待 L1/L2 源码核对。
- [ ] `[OPEN]` `dsh-agent-team` 毕业并合流 `dsh-subagent` 树后，若未来补上成员异构配置或 worktree 隔离，生态自建 roster 的剩余存在理由还有哪些？

---

## 证据与边界

> 核对时点 2026-12-19；宿主固定 `@deepseek-ai/dsh@0.3.0-rc.4`（388 包），名单 `edb224dca`（16,390 条）。

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| `kick()` 吞掉 turn 内错误，只留 `agent/error` 事件出口 | `[SRC-DSH]` | `dsh-agent-loop/lib/index.js:690-693`（`0.3.0-rc.4`） | 只证明错误不会从 kick 返回；调用方需自行监听 |
| 工具执行前有 `tools/pre-execute` waterfall 与单调 `tools.guard()` | `[SRC-DSH]` | `dsh-tools/src/pipeline.ts:315`、`lib/index.js:846-856`、`README.zh.md:96,120` | 只覆盖工具调用路径，shell 内部不经过 |
| `dsh-atomic-write` 提供 `withFileLock`（PID 判活接管），无 `fsync`、限单机单 PID 命名空间 | `[SRC-DSH]` | `dsh-atomic-write/lib/index.js:63,126,176,207`、`README.md:85,124-127` | 解决 R4a/R4b 单机覆盖写，非崩溃耐久、非写路径 fencing |
| `dsh-agent-team` 毕业后保留 `expectedRevision` CAS 与建议性 `writeScopes` | `[SRC-DSH]` | `dsh-agent-team/README.md:77,134,142,150,196`、`lib/index.js:163,478` | 单进程共享 checkout，无自动释放 owner |
| `agent-teams`（0.1.30 仍进程内锁）、`teams-x`（0.2.0 无锁）、`file-claim`（无 epoch） | `[SRC-TARGET]`/`[RUN]` | 各自 memo + R3/R4a/R4b/R5 + `_digested/01-agent-teams.md` | R4a/R4b 为模块级复现 |
| `DSH-taskboard`（0 ms `database is locked` + `requireHuman`）与 `odai`（`fsyncSync` JSONL + 8 工具） | `[SRC-TARGET]` | `_digested/view_workflow/multi-agent/02-dsh-taskboard.md`、`governance/01-odai.md` | 源码级复核；`dsh-agent-orchestrator`/`dsh-superagent-ptc` 仅核到 `[DOC]` |
| 生态样本普遍“三笔税只交一笔” | `[OBS]` | 本册 18 样本 + 5 类延伸参照横向归纳 | 归纳性判断，不是可证伪实验 |

**未验证**：`dsh-agent-orchestrator` 与 `dsh-superagent-ptc` 源码实现、真实多进程下 `withFileLock` 在容器/NFS 的误接管实测，均标 `[OPEN]`。
