# FAQ on Digested · 基于消化材料的二次研究

这个目录不是面向学习者的 FAQ。这里的每一个问题是我们在阅读 `_digested/` 材料、翻本仓库源码的过程中**自己产生的困惑**,答案需要跨越多个专题条目、甚至结合源码才能综合出来。

简单说:**一子目录 = 一个探究过的问题,答案是自己综合出来的,不是从某一份材料里直接抄的。**

> **当前研究基线**:涉及行为的结论以 awesome-dsh-plugin `main@c18ba4a0d4f7bc8334a460b07c08e09a56f6868a`(2026-09-30)为准;各问题若初问于更早快照,会在文内显式标注多基线并重算(答案里保留 2286 / 3552 / 4392 三代基线值)。旧 checkout 只用于变更史,不能替代当前源码验证。**自采的下载数字仍是 `snap-2026-09-12` 口径**(0002 轮完整自采未完成,见 [`01_ecosystem-distribution/data-notes.md`](01_ecosystem-distribution/data-notes.md))。
>
> **0008 时效提示(2026-12-05)**:上游已推进到 `main@9dd2d8e54`,注册表 **14730 条**(较 A01 的 4392 口径 +235%)。A01 的**分类构成与下载数字没有重算**,仍是 4392 基线;当前分类/标签计数请以 [`_digested/ecosystem/`](../_digested/ecosystem/00-map.md) 为准。0004 复核确认 11 个场景带的聚合方向未变(增强类合计仍过半、壳类仍居单一场景带首位);0005–0008 只做结构重算,没有新增定性反例(0008:ui 2917 仍最大、head5 占比 54.1% 微升、无大类漂移)。
>
> **0007 时效提示(已被 0008 取代)**:0007 时注册表为 13136 条,较 A01 的 4392 口径 +199%。
>
> **Q02 的基线另算**:它不依赖 A01 的 4392 口径,注册表冻结在 `main@8f1a1800e`(13136 条,2026-11-25),上游原型钉 `deepseek-ai/dsh-superagent-prototype@8c32a9dc`,星标为 2026-11-25 实时 API 值。见 [`02_superagent-dependents/`](02_superagent-dependents/question.md)。**0008(2026-12-05)时效**:注册表已到 `main@9dd2d8e54`(14730 条),同款 grep 同名命中 16→**20**(+4:`superagents-lab/dsh-s1`、`HiSeax` 子包换名后仍在、`geyonder/dsh-superagent-fleet`、`wychmod/dsh-mini-superagent` 等,是否真依赖待克隆验证);已入册 16 家的分析在其冻结日期内仍有效。

## 和 `_digested/` 内置问题的区别

| | `_digested/` 各专题的待答问题 | `_faq_on_digested/` |
|---|---|---|
| 范围 | 单专题内的问题清单 | 跨专题的综合问题 |
| 答案来源 | 单一专题的整理 | 多份材料 + 源码的综合推断 |
| 本质 | 该专题的消化大纲 | 研究过程的归档 |

## 目录结构

```text
_faq_on_digested/
├── 00-index.md            # 你正在看的文件
├── <NN>_<question-slug>/  # 一个问题 = 一个子目录
│   ├── question.md        # 问题描述 + 背景
│   └── answer.md          # 答案 / 分析 / 结论
```

子目录内自由组织。关键是**引用来源要标注清楚**。

## 命名约定

子目录用英文 slug 简述问题主题,`NN_` 数字前缀按创建时间排序(01 最早)。

## 已有的问题

| # | 问题 | 一句话答案 |
|---|------|-----------|
| [01](01_ecosystem-distribution/question.md) | 当前收录的插件呈什么分布?(技术/业务/用户体验三视角) | 技术上造桥、业务上修渠、体验上装窗 |
| [02](02_superagent-dependents/question.md) | 到底有多少 DSH 插件依赖 `dsh-superagent`?它们利用了什么、解决什么问题? | 16 个名字命中里 9 个真依赖(6 代码级 + 3 契约级),3 个同设计、4 个无关;上游不在注册表,唯一过百星的依赖者是 HiSeax 的 Windows 分叉 |

后续候选方向:

- 为什么 3552 个插件用一 YAML 一文件而不是一个大 JSON?
- README 与站点谁先谁后,合并一次 PR 触发几次重建?
- fork 上没有 secrets 时,哪些门禁/探针能在本地复跑?

## 引用规范

引用 `_digested/` 用相对路径:

```markdown
../_digested/mechanics/system/00-map.md
```

引用源码标注 commit hash,避免链接随时间失效。

## 验证

修改后运行:

```sh
node _digested/verify.mjs
```

它检查严格 UTF-8、LF 换行与单个结尾换行、相对链接与锚点。

数字类事实的新鲜度复核仍是人工步骤:上游合入后，按 `_digested/_change_log/` 复核各答案的关键结论，不把「当前 checkout」当成新基线。
