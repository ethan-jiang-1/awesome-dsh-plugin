---
title: "leverage · 影响面与杠杆"
domain: layer
kind: index
positioning: "本层唯一入口：说明这套研究回答什么、文件怎么分工、按目的怎么读。"
read_when: "第一次进这个目录；或不确定该读哪一篇时。"
status: living
updated: 2026-12-19
budget: 260
---
# `leverage/` · 影响面与杠杆(第二轴)

> **一句话**:[`ecosystem/`](../../_digested/ecosystem/00-map.md) 回答「有什么」;这一层回答「**它占了哪条缝、改到多深、代价是什么、什么时候会坏、别人能抄哪一行**」。
> **不是**:插件推荐榜、功能分类、安装教程。它是**深读层**——**不是每一条都值得研究**:先过门,再立卡。
> **状态**:两域成稿（2026-12-19 升版复核）；协作另册（[`../leverage-agent-collaboration/`](../leverage-agent-collaboration/README.md)）；产品线另册（[`../leverage-reshape-product/`](../leverage-reshape-product/README.md)） ｜ 篇数以 [catalog](./catalog.md) 为准 ｜ 基线:名单 `edb224dca`(Sync 0009, 16,390 条, 2026-12-19) · DSH **`0.3.0-rc.4`**(388 个 `@deepseek-ai/*` 包)

## 0. 三个入口

| 你要什么 | 去哪 | 你会拿到 |
|---|---|---|
| **拿走东西**(写插件/评审/选型) | **[BORROW](./BORROW.md)** | 8 条任务路由 + 两域最小集 + 6 条跨域法则 + 7 问 + 陷阱 |
| **查某一篇** | **[catalog](./catalog.md)** | 全部文件的 kind / 定位 / 能拿走什么 / 什么时候读,可直接 grep |
| **知道凭什么** | **[horizon](./horizon.md)** | 准入门 A–G、分级 S/A/B/C、每条必写的六项 |

**只读一次的话**:打开 [BORROW](./BORROW.md) §1,找到你那一行,按它给的出处读。**不要从目录树开始通读。**

## 1. 为什么有这一层

DSH 的扩展面是有限、可枚举的:seam(fs/shell/sandbox/llm/subagent/workflow…)、slot(sidebar/conversation/settings…)、layer(profile/bundle/patch)、policy、preset、protocol。**插件的影响面,取决于它占了哪类位置,而不取决于它提供了多少工具。**

所以评估要问「它占了什么位置」,分类回答不了这个问题:同属 UI 类的两个插件,一个只换配色,一个把产品形态改掉。

**本层的验收判据**:把任意一篇卡给一个没读过该插件的工程师,他能不能在半天内做出一个**形状对、细节对、知道哪里会塌**的实现。做不到就是深度不够。

## 2. 读之前:五个最容易读错的地方

1. **域不是分类树。** 一个样本可以同时出现在多个域(重叠 41–44%);「属于哪个域」取决于你问哪个问题。
2. **计数不是证据。** 名单一直在涨,任何 `N / 总数` 明天就变;所以本层不写命中数,只写「谁被谁提到」「替代了哪个官方对象」「哪条缝」这类可回读的事实。**「稀缺 / 唯一」是人工判断,标 `[OBS]`。**
3. **能力披露缺失 ≠ 安全,空披露 ≠ 无能力。** `capabilities.json` 仍冻结于 2026-09-24 静态扫描（覆盖 **3,724 / 16,390 = 22.7%**）；目录另含 **1,030 / 16,390（6.28%）** 条人工核验的 HTTP 无鉴权路由风险披露。披露 / 策略 / 强制 / 判决是四件事。
4. **星标、下载、实时 API 是三套数。** 引用必须带日期;星标 ≠ 使用量;npm 包名 ≠ 仓库名。
5. **BORROW 的 `[OBS]` 法则是综合判断。** 引用请引一手卡片;`inferred` 的断言不要写成 `observed`。

## 3. 目录长什么样

目录里只有三种东西:

| 层 | 是什么 | 会长吗 | 约束 |
|---|---|---|---|
| **骨架** | 本文件、[00-map](./00-map.md)、[horizon](./horizon.md)、[BORROW](./BORROW.md)、两域 README | **不随样本长** | 行数预算(frontmatter `budget`),超了要删/移 |
| **叶子** | `card` / `sample` / `_证据/` | 随便长 | 每篇 frontmatter + 借用节 |
| **文档** | [catalog](./catalog.md) | 手工补 | 加卡时补一行;数量不在这里维护 |

七种角色(frontmatter `kind`):

| kind | 是什么 | 例子 |
|---|---|---|
| `index` | 目录/索引 | 本文件、catalog、[PROVE-00](./lever-prove-output/00-sample-lineage.md)；协作册另见 [`encyclopedia`](../leverage-agent-collaboration/encyclopedia.md) |
| `charter` | 规则页:收什么、怎么判 | 00-map、horizon、两域 README |
| `guide` | 借用总入口 | [BORROW](./BORROW.md) |
| `playbook` | 横向框架/手册 | [PROVE-10](./lever-prove-output/10-quality-control-playbook.md)、[LIMIT-09](./lever-draw-limit/09-control-budget.md)；协作册见 [`coordination`](../leverage-agent-collaboration/coordination/README.md) |
| `card` | 一个机制/环节/控制点一篇 | [PROVE-05](./lever-prove-output/05-custody-chain.md)、[LIMIT-03](./lever-draw-limit/03-second-model.md) |
| `sample` | 一个样本一篇 | **本册无样本卡**（样本已随协作域迁出，见 [`../leverage-agent-collaboration/`](../leverage-agent-collaboration/README.md)） |
| `evidence` | 原始摘录,只作溯源 | 各域 `_证据/`（产品线的证据在 [`../leverage-reshape-product/`](../leverage-reshape-product/README.md)） |

## 4. 两个域：两个并列的问题（+ 协作册 / 产品线另册）

**分析单位不同**——这正是各目录长得不一样的原因,不是混乱。**协作域已独立成册**：`../leverage-agent-collaboration/`；**产品线另册**：`../leverage-reshape-product/`。两者都不参与本层统计。

| 域 | 一句话问题 | 分析单位 |
|---|---|---|
| [**产品线（另册）**](../leverage-reshape-product/README.md) | 从插件到 profile 到独立壳，怎么把 DSH 装成产品 | 25 张样本卡（不参与本层统计） |
| [PROVE](./lever-prove-output/README.md) | 门禁装在哪一环,产物凭什么算完成 | 一个门禁位置(一环一卡) |
| [LIMIT](./lever-draw-limit/README.md) | 谁能碰什么,由谁强制,留下什么证据 | 一个控制点/预算(一卡一样本) |

两域没有先后,学习顺序由这张表固定。**样本重叠是正常的**:独立性靠「主读单一归属 + 不引用他域结论」保证,不靠样本不重叠。

## 5. 怎么读

**按目的路由**(详细版在 [BORROW §1](./BORROW.md),这里只给入口):

| 你要干什么 | 先读 |
|---|---|
| 做产品（插件 / profile / 独立壳） | [产品线 README](../leverage-reshape-product/README.md)（另册） |
| 做多 agent / 跨机 | [协作册 README](../leverage-agent-collaboration/README.md) |
| 做质量门禁 | [PROVE-01](./lever-prove-output/01-quality-chain.md) 六环 → [PROVE-10](./lever-prove-output/10-quality-control-playbook.md) |
| 做安全/权限 | [LIMIT README](./lever-draw-limit/README.md)「借法一览」→ [LIMIT-09](./lever-draw-limit/09-control-budget.md) |
| 选一个装上 | catalog 的 `sample` 行 → 卡的失败模式/评估清单 |
| 评审别人的方案 | [BORROW §4](./BORROW.md) 七问 + 各卡评估清单 |
| 继续挖 / 回源 / 提缺口 | [BORROW §6](./BORROW.md) + [horizon](./horizon.md) §8 |

**给 agent 的五条检索式**(不用读全目录):

```sh
sed -n '1,80p' _leverage/leverage/catalog.md # 全量菜单（手工维护）
grep -rl '^kind: sample' _leverage/leverage --include='*.md' # 只要样本卡
grep -rn '^read_when:.*冲突' _leverage/leverage --include='*.md'
grep -rn -E '^#{2,3} .*(借鉴|搬走|借用|照抄|食谱|配方|移植)' _leverage/leverage
node _leverage/verify.mjs # frontmatter / 链接 / 锚点
```

## 6. 文件约定

**每一篇都有 frontmatter**,`verify.mjs` 硬校验七个必填键(`title` / `domain` / `kind` / `positioning` / `read_when` / `status` / `updated`)；`takeaway` 按 kind 条件必填，`budget` 可选。完整定义与写入规则在 [00-map §文件约定](./00-map.md),这里只留三条:

1. **不放会漂的数字**(星标/下载/版本/基线日期)——留在正文页头。
2. **`card` / `sample` 必须有借用节**(标题含 借鉴/搬走/借用/照抄/食谱/配方/移植),否则 verify 失败。
3. **规则只有一个源**:准入/分级看 [horizon](./horizon.md);两域 README 里的副本是摘要,冲突以源为准。

**新增文件命名**:`<域>/NN-<ascii-slug>.md`；本册不再新增样本卡（样本规程在协作册）。编号域内递增、不复用、不重排;退役保留编号改 `status`。**老文件不改名**(外部引用与锚点稳定)。

## 7. 证据、坐标与深度

> **证据规矩的单一源**：[`EVIDENCE.md`](./EVIDENCE.md)。它把本节四个标签细化为 `[DOC]`/`[SRC-TARGET]`/`[SRC-DSH]`/`[TEST]`/`[CI]`/`[RUN]`/`[OBS]`，并规定机制卡必须有“证据与边界”；协作册样本的 memo 规程见 [`../leverage-agent-collaboration/EVIDENCE.md`](../leverage-agent-collaboration/EVIDENCE.md)。审计进度见 [`AUDIT.md`](./AUDIT.md)。

**四个基础标签**(每条结论至少标一个):

| 标签 | 含义 |
|---|---|
| `[DSH]` | 原生机制,引用 `@deepseek-ai/<pkg>@<version>` 的 README/配置 |
| `[CAT]` | 生态事实,引用 `owner/repo`;注明是 catalog 描述还是能力披露 |
| `[OBS]` | 观察者判断(可争论),必须给反例或失效条件 |
| `[OPEN]` | 未验证,留给下一轮 |

**几套时间口径,不可互证**:

| 口径 | 值 | 谁维护 |
|---|---|---|
| 名单 | `edb224dca`(Sync 0009, 16,390 条 / 15,788 仓, 2026-12-19) | [`ecosystem/`](../../_digested/ecosystem/00-map.md) |
| DSH 运行时 | `@deepseek-ai/dsh@0.3.0-rc.4`(388 个 `@deepseek-ai/*` 包) | 本机安装目录 |
| 能力披露 | `data/capabilities.json`,冻结于 2026-09-24（**22.7%**）+ HTTP 无鉴权披露 **1,030 条（6.28%）** | 旧静态扫描 + 目录人工核验 |
| 星标/下载 | 历史边车（2026-09-30 / 09-12）+ 实时采样（2026-12-19） | 不可互证 |
| commit | PROVE 20 仓已锁（含 `odai`/主动式 Agent）；LIMIT 11 仓 40 位 SHA 已锁 | [PROVE-00](./lever-prove-output/00-sample-lineage.md) · [LIMIT README](./lever-draw-limit/README.md) |

**证据强度分域,不能互推**:

| 域 | 源码 | 坐标强度 | 影响力口径 |
|---|---|---|---|
| 产品线 | 逐卡标注源码级 + 固定版本 memo | `repo@commit`（另册） | 另册 catalog + 实时采样 |
| CROSS（另册） | 18 样本逐文件读过 + 同号 memo | **`repo@commit`** | 实时采样 |
| PROVE | 核心样本读过实现 + 3 份 ★★★ 源码卡对照 | **`repo@commit`**（20 仓） | 锁定抓取 + 2026-12-19 实时 |
| LIMIT | **11 仓源码逐项核验（`[SRC-TARGET]`）+ 个人 Agent ★★★ 源码卡** | **`repo@commit`（40 位 SHA）** | npm 锚点 + 2026-12-19 实时 |

**深度阶梯**(每级一跳,回源路径不会断):

| 层 | 你要的 | 去哪 |
|---|---|---|
| L0 | 一句话结论 | [BORROW §2/§3](./BORROW.md);域 README 标语 |
| L1 | 判断框架 | 域 README 骨架表 + 卡的「评估清单」 |
| L2 | 机制怎么落 | 卡的机制节 / 样本的「设计思路」 |
| L3 | 我该抄哪一行 | 卡的借用节 |
| L4 | 凭什么信 | 页头 `[DSH]`/`[CAT]`/`[OBS]` + 坐标 + 原文 |
| L5 | 一手源 | `repo@commit` / npm / 官方包 |
| L6 | 还没解决什么 | [BORROW §6](./BORROW.md) + 各域「待答」 |

**回源五步**在 [BORROW §6.4](./BORROW.md)。

## 8. 生长协议:加的是叶子,宪章不跟着长

| 变化 | 写哪里 | 不要动 |
|---|---|---|
| 新样本过门,S/A | 新卡(frontmatter + 借用节);catalog 补一行 | 所有骨架 |
| 新样本只到 B | 不立卡;域表一行对照,或不写 | 所有骨架 |
| C 级反例 | 对应卡失败模式表一行 | 所有骨架 |
| 现有 S/A 掉门 / 退役 | 该卡 `status` + 域表一行;保留编号,不删不改名 | 所有骨架 |
| 某条跨域法则被推翻 | [BORROW §3](./BORROW.md) 改一行 | 其他 |
| 新域出现 | 必须满足:新位置 + 多个过门样本 + 两域都装不下;才加目录/枚举/README 一行/BORROW 一行（产品线是另册，不在此列） | 两域正文 |
| 上游同步 | 只改受影响卡的 `updated` 与 `[DSH]` 断言 + 层级基线 | 其他 |
| 数字口径变 | 该域 README 基线说明 + 相关卡数字 | 其他 |

**五条不变量**:① 骨架不随样本数增长(`budget` + 只列 S/A);② 全量清单只维护一张(catalog),不散在各处;③ 借用层按任务分,不按样本分(BORROW 不随样本改);④ 一个样本只在一处完整论证;⑤ 编号域内递增、不复用、不重排。

## 9. 校验

```sh
node _leverage/verify.mjs # frontmatter / 链接 / 锚点 / 编码
```

**只校验文件自洽,不校验计数**——名单在涨,任何全局数字都不是稳定真值。

## 两域并行作业契约

> **已归档**:两域已经收工（协作域 2026-11-01 另册，产品线另册），本节只解释「为什么几份宪章的写法不一样」,并保留给引用它的域 README。日常阅读不需要它。

两域曾由三个彼此独立的会话分头研究。独立性靠结构,不靠约定:

| # | 约束 | 具体做法 |
|---|---|---|
| 1 | **自足** | 每个域的 README 自带准入、分级、本域基线说明;不引用其他域的结论 |
| 2 | **不写共享件** | 域会话只写自己的 `lever-*/`;共享件只读 |
| 3 | **主读单一归属** | 每份官方包、每个 S/A 样本只指定一个主读域;其他域可借一句,不深读、不立卡 |
| 4 | **声明式分界** | 重叠情形由本层事先裁定;域内只写划给自己的那一半 |
| 5 | **冻结基线** | 每域只引用 2026-10-31 快照 |

**这条契约的代价**:四份宪章有重复的准入段、四种不同的卡片骨架。**消除它们不是目标**——正文已经带证据行号,重写只会掉信息。现在用「规则单一源(horizon)+ frontmatter + catalog」把差异收在检索层,而不是把内容抹平。
