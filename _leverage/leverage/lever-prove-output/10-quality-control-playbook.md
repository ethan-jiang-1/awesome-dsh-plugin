---
title: "质量控制手册：64 条原则总表"
domain: prove-output
kind: playbook
positioning: "质量控制手册：12+3 个生态样本（含 odai 与主动式 Agent）的横向结论与 64 条编号原则。"
takeaway: "Q/V/F/A/E/R/P/C 八组 64 条原则 + 八问评估；补入 odai 不可变快照与主动式灰度/人工验收。"
read_when: "要写/评审质量插件；或要把原则贴进设计文档引用（「按 Q3 处理」）。"
status: observed
updated: 2026-12-19
---
# 10 · 质量控制手册：十二个生态样本的横向结论

> **状态**:`observed`(横切 [02](./02-goal-gate-hard-floor.md)–[09](./09-discipline-loop.md) 八张卡 + [01](./01-quality-chain.md) 原生层 + `odai`/主动式 Agent 对照) · **基线**:DSH `0.3.0-rc.4`(388 包) · 名单 @ `edb224dca`(Sync 0009, 16,390 条)
> **样本**:12 个主样本 + 3 个深度源码对照（`orziz/odai`、`HiSeax/dsh-windows-superagent`、`MYCF711/dsh-session-superagent`）+ `0.3.0-rc.4` 原生包（含 `dsh-goal`、`dsh-atomic-write`）
> **一句话**:质量控制不是选一个更严的评审,是回答四个问题——**门装在哪、判什么、错了怎么办、谁有权说「过了」**。即便是 `0.3.0-rc.4` 补齐 256 轮持久化 `dsh-goal` 与 `withFileLock` 后，以及生态长出 `odai` 不可变快照与主动式 Agent 后，所有样本仍收敛到同一条底线：**确定性否决 + 不可变输入绑定 + 人类保留最终验收权（grill / ack / 无 `decide`）**。

本卡是问答式的:先给结论表,再逐条给证据与反例。它不是新的一段论述,是前面八张深挖卡的**交叉引用网**。

---

## 0. 一句话结论(先看这张表)

| 问题 | 生态的答案 | 成本 | 证据 |
|---|---|---|---|
| **门能装在哪?** | `tools/pre-execute`(动作前)、`agent/turn-stopping`(轮末)、`llm/stream`(文本层)、外部进程(会话外)、UI 槽位(人事后) | 越靠前越硬、越贵、越容易误杀 | [02](./02-goal-gate-hard-floor.md) §3 · [06](./06-judge-placement.md) §2 · [07](./07-foreign-runtime-acceptance.md) §3 |
| **判什么?** | ①命令/契约是否满足 ②断言是否有出处 ③结论是否与证据矛盾 ④产物版本是否被接受 ⑤流程是否走完 | ①最便宜可机械 ②便宜但漏判 ③贵但能发现矛盾 ④不需要模型 ⑤最贵 | [02](./02-goal-gate-hard-floor.md)、[04](./04-evidence-index.md)、[03](./03-turn-end-reconciliation.md)、[08](./08-delivery-receipt.md)、[09](./09-discipline-loop.md) |
| **判错怎么办?** | fail-closed / fail-open / 转人工(REVIEW、BLOCKED、rework) | 没有「等人」状态的门,压力下会变成放行 | [02](./02-goal-gate-hard-floor.md) §3.5 · [07](./07-foreign-runtime-acceptance.md) §6.1 |
| **谁有权说「过了」?** | 门禁自己(重跑) > 外部运行时 > 另一个模型 > 同一个模型 > agent 自述 | 权限越高越可信,但越高越难落地 | [02](./02-goal-gate-hard-floor.md) §5.1 · [06](./06-judge-placement.md) §5 |

**如果只记一句**:**门禁的力量来自「它不需要被拦者同意」,而不是来自它判得多准。**

---

## 1. 门装在哪:一张「接缝 → 能力」表

| 接缝 | 能看到什么 | 能改变什么 | 谁用了 |
|---|---|---|---|
| `tools/pre-execute` | 待执行的工具名 + 参数 | **阻止副作用**;返回 `{kind:'deny'}` 或 `ask` | `goalloop`(拦完成声明)、`second-angle`(`ctx.tools.guard()`) |
| `agent/turn-stopping` | 轮次即将关闭这一事实(+可 `steer`) | **不关轮**,让模型再说一遍 | `answer-reviewer`、`quality-review`、`second-angle`、`quality-gate` |
| `llm/stream` | 模型的**流式字节** | **扣住文本**,发送前替换 | `self-review` |
| 外部进程 | 一切它自己去取的东西 | 会话**无法参与**的判定 | `dsh-verify`(真浏览器)、`veriscope`(读导出)、`gungnir-verify` |
| UI 槽位(`conversation.view`) | 文件与哈希 | **人**的决定(模型无权) | `workproof` |

### 三条硬事实(不是观点)

1. **`agent/turn-stopping` 拿不到本轮草稿,也不能改已发送的文本。** `[DSH]` `dsh-agent/README.md` 原文:`agent/turn-stopping` **runs before an otherwise completed turn closes and can steer to keep it open**——它能**阻止关闭**,不能**改写**。`self-review` 的 README 独立复述了同一事实(载荷只有 `{agent, turn, signal}`)。
2. **DSH 没有拦截最终文本的机制。** `[CAT]` `evidence-gate` 自己写的:「harness 没有任何机制能拦截最终文本」。要真拦,只有 `llm/stream` 扣留这一条路。
3. **`llm/stream` 全库只有 7 条自述**(),`agent/turn-stopping` 只有 **2 条**。**最硬的两个接缝,是生态用得最少的两个。**


**推论**:生态的「质量」供给(门禁/验收类样本很多 `[CAT]`)**绝大多数挤在「轮末再问一次模型」这一格**,而这一格恰好是**最不能改变结果**的一格。这不是懒,是接缝知识的分层:`turn-stopping` 有官方文档、名字直白、示例多;`llm/stream` 是传输层,没有「质量」的语义,要想清楚才知道该去那里。

---

## 2. 判什么:五种判据,按「可机械程度」排序

| 判据 | 需要模型吗 | 能发现什么 | 不能发现什么 | 代表 |
|---|---|---|---|---|
| **命令通过** | 否 | 契约里写下的东西坏了 | 契约没写的、命令测不到的 | `goalloop` 重跑 AC;`quality-gate` 4 条白名单 |
| **断言有出处** | 否 | 「完全没依据」的声称 | 同义改写(漏判)、出处与结论矛盾 | `evidence-gate` 五级阶梯 |
| **结论与证据矛盾** | **是** | 说反、夸大 | 证据本身错、判官被带偏 | `second-angle` 四等判决 |
| **版本被接受** | **否**(靠人) | 交付物被改后旧接受失效 | 内容对不对 | `workproof` |
| **流程走完** | 部分是 | 没跑测试就交付 | 跑了一个没用的测试 | `doublecheck` |

### 2.1 「命令通过」的边界,goalloop 自己写清楚了

它的判定是重跑每条 AC 的 check,**零模型参与**。但它同时列了三条不采信(见 [02](./02-goal-gate-hard-floor.md) §5.1),其中最锋利的一条是:**检查自己改了工作区(`check-mutated-tree`)→ 判定无效**。

**「测量不能改变被测对象」是一条常被忽略的质量要求。** 生态里大量「验收脚本」会把产物写脏(写缓存、写日志、生成 lock 文件),然后下一次判定就基于被污染的现场。

### 2.2 「断言有出处」的边界:关键词 vs 语义

`evidence-gate` 用索引 + 关键词,**同义改写即失效**;`second-angle` 用模型对账,**能发现矛盾但会误报**。两者不互补只有一处:**没人把它们串起来**(先便宜筛、再贵的判)。这是本域 [04](./04-evidence-index.md) §10 的第一条开放问题。

### 2.3 一条容易被忽略的判据:**证据的**新鲜度

`goalloop` 的 `treeDigest` 绑定、`veriscope` 的回执失效、`workproof` 的 `stale`,三者是同一件事的三个实现:

> **判决必须绑定一次具体的输入;输入变了,判决作废。**

它们的差别只在粒度:整棵树的摘要(goalloop)、策略 + 输入 + 环境(veriscope)、单文件哈希 + 大小(workproof)。

---

## 3. 判错怎么办:失败语义表

| 样本 | 默认失败方向 | 「等人」状态 | 谁能解 |
|---|---|---|---|
| `goalloop` | **fail-closed**(判不了就拦)+ 停手 + 重试三种并存 | `BLOCKED`(假完成 ≥2)、`rounds-exhausted`、`time-budget` | 人(`/goal-reset`、重新盖章、加预算) |
| `second-angle` | 对账 **fail-open**;动作扫描 **fail-closed** | — | — |
| `answer-reviewer` | **解析** fail-closed;上限用尽则放行 | `capped`(标在 chip 上) | 人(调阈值) |
| `self-review` | **fail-open**(任何异常/超时/拿不准 → 放行原稿) | — | — |
| `veriscope` | **三值**,`REVIEW` 永不转 PASS | **`REVIEW` 本身** | 人(必须接手) |
| `workproof` | 人决定;文件异常 → `missing`/`unverifiable`/`stale` | 无(等人看,但不阻塞) | 人 |
| `doublecheck` | **`remind` 默认不阻断** | `rework required` | 人(回计划模式) |
| `orziz/odai` (`@8bd12891`) | 写后 diff+test 门 + `0o600`/`fsyncSync` 账本 + SHA-256 不可变评审快照 | `unverified` 自动续跑 / 高风险降级 13 只读工具 | 人 / 控制器恢复 |
| 主动式 Agent（`HiSeax@2f3dd46e` · `MYCF711@fe1c356e`） | 默认 **`observe` 灰度**先记后切 `auto`；写操作强制 `confirm: true` | **主会话 `grill` 卡 / 人类 `watch_ack`** | 人（最终验收权） |
| `dsh-verify` | 退出码 0/1 | — | CI / 人 |

### 3.1 三条规律

**规律 1:同一插件里出现两种相反的失败方向,说明作者按「错了会怎样」分配,而不是按「严格程度」。**
`second-angle`(对账 fail-open / 动作 fail-closed)、`answer-reviewer`(解析 fail-closed / 上限 fail-open)都是这种。**这是成熟度的标志**——一刀切的 fail-closed 会让工具不被使用,一刀切的 fail-open 会让它没有价值。

**规律 2:凡是有「等人」状态的门,才真的能拦。**
`goalloop` 的 `BLOCKED`、`veriscope` 的 `REVIEW`、`doublecheck` 的 `rework required` 都给了人类一个明确的接手工位。没有这个工位的门,在流水线里只能二选一:放行,或永久卡死。

**规律 3:默认值决定门是否存在。**
`doublecheck` 默认 `remind`、`goalloop` 的 `requireStamp` 默认关、`answer-reviewer` 的 `maxChallenges` 默认 5 —— **每一个默认值都在回答「这个门默认开不开」**。评估一个质量插件时,先读默认值,再读功能。

---

## 4. 谁有权说「过了」:权限阶梯

```
① 门禁自己重跑命令            goalloop(AC 是命令行,第三方可复跑)
② 外部运行时执行             dsh-verify(真浏览器)、veriscope(纯阈值读导出)
③ 另一个上下文的模型         doublecheck(分叉子代理)、answer-reviewer(可换 provider/model)
④ 同一模型的另一次调用       second-angle 默认、self-review、quality-review 默认
⑤ agent 自己的结论           ← 不算验收
```

**阶梯的意义不是「越高越好」,而是「越高越贵」**:

- ① 需要把 done 写成命令;
- ② 需要可执行的规格/导出;
- ③ 需要第二个模型(钱);
- ④ 只需要一次调用(全部样本都在这一层有一份实现);
- ⑤ 零成本,零证据。

**生态真实分布**:绝大多数停在 ④。而 ④ 的问题是它**继承了同一个盲区**——同一个模型看不出自己犯的错,不管问几遍。`dsh-verify` 那个真实事故(`.dark` 类切了、CSS 规则没写、每次 agent 自测都通过)正是 ④ 失效的样子:**自测不是判错,是判了一个不存在的对象。**

### 4.1 一个不能省的权限:**模型的调用面里不能有 `decide`**

`workproof` 的工具动作是 `record/list/inspect/refresh/preview/export`——**没有 `decide`**。用户侧的决定走 UI/命令,需要回执 id 与当前版本。

**这是本域最干净的一条权限设计**:模型可以**产生待验收对象**,不能**签署验收结论**。任何让 agent 自己点「通过」的实现,**在所有权上就不是验收**。

---

## 5. 把八张卡缝成一条链:一个可操作的组合

生态里没有样本把这几层串起来,但把它们的**接口**摆在一起,组合是清楚的:

```
① 意图  doublecheck 的 grill(六维审问 + 规格落盘) —— 软,靠对话
② 计划  规格文件(doublecheck-spec.md / plan-lattice) —— 软,可被后续环节回查
③ 动作  quality-gate 的白名单 / second-angle 的动作守卫 —— 硬,可阻断
④ 证据  qiushi / attest-chain 记账 + evidence-gate 索引 —— 只观察,不改行为
⑤ 产物  workproof 回执(版本 + 哈希 + 人的决定) —— 硬,但只在「人点了」时
⑥ 验收  goalloop(命令)/ dsh-verify(浏览器)/ veriscope(阈值) —— 硬,但都在会话外
```

**组合的三条接口约束**(从样本里直接读出来的,不是发明的):

1. **④ 与 ⑥ 之间要有哈希对齐**:goalloop 的 `digest: sha256:` 要求证据文件落在**被评估的工作区内**;`workproof` 的基线是同一批文件的 SHA-256。**两套哈希若能对齐,「这条回执对应的产物过了那条 AC」就能被机器判。**
2. **⑥ 与 ⑤ 之间要有版本语义**:完成后若文件被改,`workproof` 判 `stale`。**没有这层,「验收通过」会在下一秒失效而无人知道。**
3. **⑤ 与人类之间要有「只有人能签」**:**模型的调用面里没有 `decide`。**这一条一旦破坏,整条链退回 ④。

---

## 6. 十二个样本的共同失败(比成功更有信息量)

| 共同失败 | 谁都有 | 为什么是结构性的 |
|---|---|---|
| **判定晚于副作用** | 除 `llm/stream` 派系外的全部 | 判定需要「结果」,而结果在动作之后 |
| **声明可绕过** | `goalloop`、`doublecheck` | 门挂在可选动作上,不触发就不过门 |
| **默认软** | `doublecheck`(remind)、`goalloop`(requireStamp 关) | 默认硬会劝退首次使用者 |
| **判官与被判者同模型** | 除显式配置外全部 | 换模型要花钱,钱是默认值里最贵的变量 |
| **规格/契约由 agent 写** | `dsh-verify`(自述)、`doublecheck`、`goalloop` | 独立性从「谁写规格」漏掉,而不是从「谁判」漏掉 |
| **报告不是完整审计轨迹** | `dsh-verify` 自述、`workproof` 自述 | 完整留存会撞上最小化留存([05](./05-custody-chain.md)) |
| **实测平台窄于宣传平台** | `workproof`(仅 macOS 本地) | 跨平台验证成本高 |

**最后一条「规格由谁写」是本域认为最容易被忽略的**:所有换运行时、换模型的努力,都可能被一个**由被判定者自己写的宽松规格**化解。`dsh-verify` 的处理方式是**明说**(review the spec separately),不是假装能防。

---

## 7. 可借鉴:可搬走的原则总表(本域的核心产出)

前面八张卡各有 6–9 条「可借鉴」,合计 **69 条**。这一节把它们**去重、编号、按用途归类**,形成一张可以贴在设计文档里的表。

**读法**:`#` 是稳定编号,可在你自己的设计评审里直接引用(「这里按 Q7 处理」)。`出处` 指向给了完整论证的卡片。`一句话` 是原则本身。**不要只看一句话就动手**——每条的「怎么搬 / 反面」在那张卡里。

### 7.1 门禁位置(Q 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **Q1** | 只拦「声明」,不拦「行为」 | 找那个**每个任务只出现一次**的动作(完成/提交/部署),门装在那里 | [02](./02-goal-gate-hard-floor.md) §7 B1 |
| **Q2** | 先选接缝,再写逻辑 | 接缝决定能改变什么,能力是次要的 | [01](./01-quality-chain.md) §6 L2 |
| **Q3** | 否决权按确定性分配 | 命令/路径可 deny;语义/打分只能 steer 或报告 | [03](./03-turn-end-reconciliation.md) §7 B4 |
| **Q4** | 同插件可有相反的失败方向 | 对账 fail-open、动作 fail-closed,按「错了会怎样」分配 | [03](./03-turn-end-reconciliation.md) §7 B5 |
| **Q5** | 判官必须装在被判者影响不到的地方 | 换上下文 / 换模型 / 换运行时,三种独立的成本差一个数量级 | [06](./06-judge-placement.md) §7 B1 |
| **Q6** | 独立性取决于**谁触发**,不是工具 | 同一条规格,MCP 调用是自查,CI 调用是验收 | [07](./07-foreign-runtime-acceptance.md) §7 B6 |
| **Q7** | 模型侧不能有 `decide` | 模型可产生待验收对象,不能签署验收结论 | [08](./08-delivery-receipt.md) §7 B4 |

### 7.2 判据与判决(V 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **V1** | 只判「有没有出处」的那一半要做成硬门 | 判语义需要模型,就不能给否决权 | [04](./04-evidence-index.md) §7 B1 |
| **V2** | 判决分级标准 = 补救动作是否相同 | 夸张 / 说反 / 无依据,三类失败三种下一步 | [03](./03-turn-end-reconciliation.md) §7 B7 |
| **V3** | 退出码给门禁,结构化判决给诊断 | 两者不可互相代替;`Exit 1` 不区分断言失败与运行时崩溃 | [07](./07-foreign-runtime-acceptance.md) §7 B2 |
| **V4** | 失败信息必须带「期望 vs 实际」 | `got "0" want "99"` 是最小充分信息 | [07](./07-foreign-runtime-acceptance.md) §7 B3 |
| **V5** | 判据要写成可匹配的形式 | 正则/路径/退出码;写不出来的那部分承认它是软的 | [09](./09-discipline-loop.md) §7 B1 |
| **V6** | 检查不能改变被测对象 | 检查前后各取一次摘要,变了就判「判定无效」 | [02](./02-goal-gate-hard-floor.md) §7 B5 |
| **V7** | 三种情况必须分开:现场变了 / 证据不支持 / 判不了 | 混成一种「失败」是误杀的最大来源 | [02](./02-goal-gate-hard-floor.md) §7 B5 |

### 7.3 防误杀与失败语义(F 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **F1** | 反误杀做成阶梯,不做阈值 | 先假设它对,逐级找放行理由,一路站不住才拦 | [04](./04-evidence-index.md) §7 B2 |
| **F2** | 弱证据放行要单独命名并计数 | `charity` / `capped` / `REVIEW`——没有名字的例外会变成默认路径 | [04](./04-evidence-index.md) §7 B3 |
| **F3** | 用「被拦下后翻案」衡量门禁价值 | `blocked` 高 + `converted` 0 = 制造摩擦而无产出,该下掉 | [04](./04-evidence-index.md) §7 B4 |
| **F4** | 有效失败方向按「可判定性」定 | 格式不符 fail-closed;语义拿不准 fail-open;依赖不可用单独报错 | [06](./06-judge-placement.md) §7 B5 |
| **F5** | 必须有「等人」状态,且不可自动消解 | `REVIEW` 永不转 PASS;清除它需要人的动作 | [07](./07-foreign-runtime-acceptance.md) §7 B7 |
| **F6** | 给「等人」状态配接手工位 | 谁看、多久看、看不了怎么办——否则它只是另一种卡住 | [07](./07-foreign-runtime-acceptance.md) §7 B7 |
| **F7** | 失败要有升级阶梯 | 第 1 次拒→指原因;第 2 次→冻结并要求人工介入 | [02](./02-goal-gate-hard-floor.md) §7 B3 |
| **F8** | 不同原因的「停下」要分别计数 | 时间 / 无进展 / 总轮数,合并成一个上限是误杀集中处 | [02](./02-goal-gate-hard-floor.md) §7 B6 |

### 7.4 记账与保管(A 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **A1** | 判决绑定一次具体输入,输入变则作废 | `treeDigest` / 策略+环境 / 单文件 SHA-256,粒度不同规则相同 | [01](./01-quality-chain.md) §6 L4 |
| **A2** | 重检永不替换基线 | 顺手更新基线 = 「文件变了」永远不会被发现 | [08](./08-delivery-receipt.md) §7 B2 |
| **A3** | 版本升级清空旧决定,但旧决定留在历史 | 「清空」和「删除」是两回事 | [08](./08-delivery-receipt.md) §7 B3 |
| **A4** | 先写「检测不到什么」 | 一张「No」表,是设计文档也是免责 | [05](./05-custody-chain.md) §7 B1 |
| **A5** | 锚点必须在链外,发布锚点是用户动作 | 锚点若在链里,可被一起重写 | [05](./05-custody-chain.md) §7 B2 |
| **A6** | 只存哈希,不存内容 | 证据系统本身是新泄密面;最小化留存是安全设计 | [05](./05-custody-chain.md) §7 B3 |
| **A7** | 校验输出是「第一个坏点 + 原因」 | 归因能力可被下游消费;`{seq, reason, kind}` | [05](./05-custody-chain.md) §7 B4 |
| **A8** | 证据绑定环境(commit / 镜像 / lock) | 决定证据在多久之后仍然有意义 | [05](./05-custody-chain.md) §7 B5 |
| **A9** | 写下退役条件 | 判据要具体到能被 `grep`;否则等于没写 | [05](./05-custody-chain.md) §7 B7 |

### 7.5 体验与默认值(E 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **E1** | 默认值决定门是否存在 | 装上 ≠ 生效;先读默认值,再读功能 | [01](./01-quality-chain.md) §6 L6 |
| **E2** | 默认软 + 一行严格模式 | 默认硬劝退首次用户;把选择权交出去 | [09](./09-discipline-loop.md) §7 B4 |
| **E3** | 零状态 = 与插件不存在逐字节一致 | 包括布局空间;预留空间也是成本 | [06](./06-judge-placement.md) §7 B3 |
| **E4** | 过程隐藏时,把**计数**暴露在产物上 | 「第2次」比一段审计日志有用 | [06](./06-judge-placement.md) §7 B4 |
| **E5** | 判决消息三件套:结论 + 数量 + 下一步 | 缺第三步,模型开始猜,用户开始烦 | [09](./09-discipline-loop.md) §7 B5 |
| **E6** | 没有超时的同步门禁 = 能把会话挂住的 bug | 延迟与拦截力必须显式兑换 | [03](./03-turn-end-reconciliation.md) §7 B6 |
| **E7** | 关闭时必须真正零成本 | 策略段装配为空串,不是「少做事」 | [04](./04-evidence-index.md) §7 B6 |
| **E8** | 提醒要去重且跨重启持久 | 第五次提醒开始污染上下文 | [09](./09-discipline-loop.md) §7 B8 |

### 7.6 工程与文档(R 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **R1** | 拒绝是值,不是崩溃 | `deny` 绝不 throw——throw 会与别的插件异常路径混淆 | [02](./02-goal-gate-hard-floor.md) §7 B7 |
| **R2** | 给每个可移植机制写「怎么搬 / 反面」 | 只写「它很好」的笔记,三个月后没用 | 全部卡的 §7 |
| **R3** | 首次运行零副作用、零网络、无 force | 没有开关的破坏性操作,不需要靠人记住 | [07](./07-foreign-runtime-acceptance.md) §7 B4 |
| **R4** | AI 起草,永远不判 | 生成段可让模型出力,判定段必须确定性执行 | [07](./07-foreign-runtime-acceptance.md) §7 B5 |
| **R5** | 声明支持范围 = 实测范围 | 显式并集 (`0.2.0-rc.2 \|\| 0.2.1-rc.3`) + 注明未验证平台 | [08](./08-delivery-receipt.md) §7 B8 |
| **R6** | 机制性断言注来源行号 | `Observed from <file:line>`;顺手暴露自己没验证的那几条 | [09](./09-discipline-loop.md) §7 B6 |
| **R7** | 路径校验的顺序不能错 | 抽取相对路径→规范化真实根→拼接→再规范化→查前缀→查类型→查链接 | [08](./08-delivery-receipt.md) §7 B6 |
| **R8** | 上限必须有,截断必须显式 | 静默只算一半会得到一个错误但对得上的哈希 | [08](./08-delivery-receipt.md) §7 B7 |
| **R9** | 「检查期间在变化」要有独立状态 | 读前/读后元数据不一致 → `unverifiable`,不是重试到一致 | [07](./07-foreign-runtime-acceptance.md) §7 B9 |
| **R10** | 用故意错的样本演示边界 | 能被复现的边界,才是被理解的边界 | [08](./08-delivery-receipt.md) §7 B5 |

### 7.7 流程与标准(P 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **P1** | 先证明缺口存在,再证明它被补上 | red 先于 green;探索性/文档类任务不套这个门 | [09](./09-discipline-loop.md) §7 B2 |
| **P2** | 对抗评审放进分叉子代理 | 子代理看快照,不看逐渐形成的结论 | [09](./09-discipline-loop.md) §7 B3 |
| **P3** | 把「团队标准」外置成目录 | 标准成为可审查的产物;改标准不改代码 | [06](./06-judge-placement.md) §7 B9 |
| **P4** | 一个任务一个标准,不要一个目录装所有标准 | 多标准冲突会让判官无所适从 | [06](./06-judge-placement.md) §7 B9 |
| **P5** | 把每个判断点写进配置表 | 配置表就是设计文档;答不上「改它会怎样」的项不该存在 | [09](./09-discipline-loop.md) §7 B7 |

### 7.8 契约与证据组织(C 系列)

| # | 原则 | 一句话 | 出处 |
|---|---|---|---|
| **C1** | 验收契约是可审阅的产物,不是一次判定 | 独立性问题从「谁判」转移到「谁写规格」 | [07](./07-foreign-runtime-acceptance.md) §7 B1 |
| **C2** | 契约被改动 = 批准失效 | 批准绑契约内容哈希 | [02](./02-goal-gate-hard-floor.md) §7 B4 |
| **C3** | 门禁自己重跑,不采信自报的执行记录 | 采信执行记录 = 把门禁变成回声 | [02](./02-goal-gate-hard-floor.md) §7 B2 |
| **C4** | 证据池按「轮」切,不按会话切 | 跨轮累积会让证据变成永久授权 | [03](./03-turn-end-reconciliation.md) §7 B1 |
| **C5** | 纠正本身也要有出处 | 引用必须能在原始输出里 `indexOf` 命中 | [03](./03-turn-end-reconciliation.md) §7 B2 |
| **C6** | 审计是幂等操作 | 一轮只审一次,在 steer 发出前就标记 | [03](./03-turn-end-reconciliation.md) §7 B3 |
| **C7** | 子代理证据是一等公民 | 只认本会话会误杀正确的协作结果 | [04](./04-evidence-index.md) §7 B5 |
| **C8** | 判决绑产物 id,不绑轮次 id | 否则 UI 与决策会对「这个分数属于哪条答案」产生分歧 | [06](./06-judge-placement.md) §7 B2 |
| **C9** | 三层分离:声称 / 观测 / 决定 | 第二列(不证明什么)写不出来,说明还没分清 | [08](./08-delivery-receipt.md) §7 B1 |
| **C10** | 自证有分辨力,并公开失败清单 | 干净对照与埋雷案例共享同一份证据,否则会靠关键词蒙对 | [03](./03-turn-end-reconciliation.md) §7 B8 |

---

### 7.9 如果只想记七条

给没时间读全部 64 条的人:

1. **Q3 否决权按确定性分配** —— 90% 的质量插件失误在这条上。
2. **E1 默认值决定门是否存在** —— 装上不等于生效。
3. **A2 重检永不替换基线** —— 一条能让整个机制从有效变成无效的细节。
4. **F5 必须有「等人」状态** —— 二值判决必然把不确定判成通过。
5. **Q7 模型侧不能有 `decide`** —— 否则它不是验收。
6. **C3 门禁自己重跑** —— 采信自报的执行记录,门禁就是回声。
7. **R1 拒绝是值,不是崩溃** —— 多门禁共存时的第一条纪律。

**这七条互不重叠,合起来覆盖了本域全部结构性结论。** 其余 57 条是它们的细节展开与工程实现。
## 8. 一份可执行的检查顺序

给任何一个「质量插件」做评估,按这个顺序问八句:

1. **它挂在哪个接缝?** 说不出接缝的,是提示词。
2. **它能改变什么?** 阻止动作 / 扣住文本 / 让模型重说 / 事后记账 / 给人看。
3. **它判什么?** 命令、出处、矛盾、版本、流程——五选一或几。
4. **它不证明什么?**(没写「不」的工具,通常把「哈希」当成了「正确」)
5. **判错时往哪边倒?** fail-closed / fail-open / 转人工。
6. **有没有「等人」状态?** 没有的话,它在压力下会静默放行。
7. **默认值是提醒还是阻断?** 默认软的门,**装上不等于生效**。
8. **谁有权说「过了」?** 模型侧若有 `decide`,它就不是验收。

---

## 9. 开放问题

- [ ] `[OPEN]` 八张卡给出的组合(§5)从未被任何一个样本完整实现。缺的是**接口对齐**(哈希、版本)还是**产品意志**?
- [ ] `[OPEN]` 「规格由谁写」能否被独立化并获得本域承认?现有样本里没有任何一个做法能回答它。
- [ ] `[OPEN]` 生态默认值集体偏软(remind / fail-open / requireStamp 关)。若某个发行版搞一个「默认硬」的 profile,采纳率会怎样?这是 `lever-reshape-product` 的默认值问题,但答案会决定本域结论的可用性。
- [ ] `[OPEN]` 本域目前只把 `tools/pre-execute` 当「门禁位置」引用,具体的权限词汇与强制点属 `lever-draw-limit`。若那一半的研究结论变化,本卡 §1 的接缝表需要同步吗?(契约允许各自独立,但需要一次对表。)
- [ ] `[OPEN]` 八张深挖卡里 `observed` 与 `inferred` 混在一起。若把「每个 `observed` 必须注源码行号」升级为硬要求(借用 `doublecheck` 的写法),本域有几条会掉级?

---

## 证据与边界

> 核对时点 2026-12-19；宿主固定 `@deepseek-ai/dsh@0.3.0-rc.4`（388 包）；本章是横向 playbook，所有样本锁定 commit 见 [`00-sample-lineage.md`](./00-sample-lineage.md)。

| 主张 | 标签 | 来源/核对方式 | 边界 |
|---|---|---|---|
| 门禁可装在 `tools/pre-execute` / `tools/post-execute` / `agent/turn-stopping` / `llm/stream` / 持久化检查点五类宿主位置；`0.3.0-rc.4` 补齐 `dsh-goal`（256 轮）与 `dsh-atomic-write` `withFileLock` 但仍无 `fsync` 与原生验收门 | `[SRC-DSH]` | `dsh-tools/lib/types/events.d.ts:17,40,48`；`dsh-agent/lib/types/runtime-types.d.ts:423`；`dsh-llm/lib/types/index.d.ts:46`；`dsh-session-checkpoint-policy/lib/types/index.d.ts:12-17`；`dsh-goal/README.md`；`dsh-atomic-write/README.md:43-85,124` | 只列接缝与原生边界；多门禁叠装组合效果需逐方案验证 |
| `goalloop@6b4b1fa` 打包产物与 `doublecheck@22fe2e0` 三处源码行号核验；`odai@8bd12891`、`HiSeax@2f3dd46e`、`MYCF711@fe1c356e` 经 ★★★ 源码卡复核 | `[SRC-TARGET]`+`[CARD]` | [`00`](./00-sample-lineage.md) §1–§2；`_digested/view_workflow/governance/01-odai.md`；`_digested/view_proactive_agent/` | 其余主样本机制据各自锁定 commit 的 README（`[DOC]`） |
| 64 条原则与“先证明后放行、默认灰度/软启动、人保留最终验收权” | `[OBS]` | 横切 01–09 的归纳框架 | 有反例（晚拦可避免死锁、早拦会推高摩擦），需按任务定 |

**未验证**：64 条原则组合在真实研发团队上的量化返工率降幅、以及多门禁共存时的统一 deny 协议，均 `[OPEN]`。
