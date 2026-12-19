# FAQ on Digested · 基于消化材料的二次研究

这个目录不是面向学习者的 FAQ。这里的每一个问题是我们在阅读 `_digested/` 材料、翻本仓库源码的过程中**自己产生的困惑**,答案需要跨越多个专题条目、甚至结合源码才能综合出来。

简单说:**一子目录 = 一个探究过的问题,答案是自己综合出来的,不是从某一份材料里直接抄的。**

> **当前研究基线（Sync 0009）**：涉及生态分布与风险面的现行结论以 awesome-dsh-plugin **`main@edb224dca`（2026-12-19，16,390 条 / 15,788 唯一仓库）**与全量实采星标快照 [`stars-2026-12-19.json`](../_digested/ecosystem/_snapshots/stars-2026-12-19.json)（15,652 / 15,788 仓 = **99.1%**）为准，宿主行为核验至 **DSH `0.3.0-rc.4`**。**Q01 已于 0009 完成全量重算**（保留 `2,286 → 3,552 → 4,392 → 16,390` 四代基线并显式记录 6 项定性反转）；**npm 月下载仍沿用 `snap-2026-09-12` 历史结构参照**（详见 [`01_ecosystem-distribution/data-notes.md`](01_ecosystem-distribution/data-notes.md)）。
>
> **Q02 归档边界（单源维护）**：[`02_superagent-dependents/`](02_superagent-dependents/question.md) 已定型为 `main@8f1a1800e`（2026-11-25，13,136 条，16 命中：9 真依赖 + 3 同设计 + 4 无关）的一次性深读快照归档；截至 Sync 0009（16,390 条），同款 grep 命中 **20 条**（**11 真依赖 + 6 设计衍生 + 3 同名无关**——新增 `chenkai2/dsh-superagent-dingtalk` D1、`ITC-cloud-soft/biz-ai#superagent-source` D2、`BioAIEvolu/dsh-superagent-ptc` / `geyonder/dsh-superagent-fleet#package` / `Jon-Gaara/dsh-agent-orchestrator` D3，并移除原 D0 `LittleChenLiya/dsh-superagent`）。**所有持续追踪、7 张 ★★★ 正式单卡与 2026-12-19 实时声量，统一由 [`_digested/view_proactive_agent/README.md`](../_digested/view_proactive_agent/README.md) 单源维护。**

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

| # | 问题 | 一句话答案 | 基线状态 |
|---|---|---|---|
| [01](01_ecosystem-distribution/question.md) | 当前收录的插件呈什么分布？（技术/业务/用户体验三视角） | 底层机制仍是「造桥→修渠→装窗」，但 4,392→16,390 出现 6 项定性反转：原生项目首进全局星标 Top 10、供给反弹至 119–201/天、长尾交付反超头部、`capabilities.json` 塌缩至 22.7%、渠道反超开发且壳件词汇升至 31.6%、实采星标中位跌至 1★（双语仍 100.0%） | **Sync 0009 已重算**（`16,390` 条） |
| [02](02_superagent-dependents/question.md) | 到底有多少 DSH 插件依赖 `dsh-superagent`？它们利用了什么、解决什么问题？ | 11-25 冻结快照 16 个命中里 9 个真依赖（6 D1 + 3 D2）、3 个同设计、4 个无关；上游不在注册表、唯一过百星依赖者是 HiSeax。**0008/0009 增至 20 命中（11 真依赖 + 6 设计衍生 + 3 无关），后续追踪已全部收归 [`view_proactive_agent`](../_digested/view_proactive_agent/README.md)** | **定格快照归档**（`2026-11-25`，持续追踪见 `view_proactive_agent`） |
| [03](03_unauthenticated-http-routes/question.md) | 无鉴权本地 HTTP 路由的风险面有多大？`capabilities.json` 22.7% 塌缩、1,179 条人工披露与 DSH `0.2.3/0.3.0` 路由准入如何拼出真实风险图？ | 人工披露已达 1,030 / 并集 1,179 条（7.19%，覆盖 3 个千星/万星插件），与冻结在 09-24 的 `capabilities.json`（22.7%）仅重叠 **21 条（1.78%）**——二者近乎正交；DSH `0.2.3+/0.3.0` 宿主默认 `auth: 'required'` 把失效方向翻转为 fail-closed，但 `0.2.2` 会静默忽略 `WebRoute.auth` 且审核只认 `npm > tarball > GitHub` 真实安装源 | **Sync 0009 新增**（`16,390` 条 + DSH `0.3.0-rc.4`） |

## 后续候选方向（16,390 条规模下的真实开放问题）

- **批量/模板化投稿密度与“真实活跃生态”占比**：在 16,390 条中 41.7% 为 `0★`、85.0% `≤5★`、单日合并峰值高达 519–873 条的背景下，如何抽样区分 AI 批量生成的模板插件与持续维护的真实生态，并估算有效活跃池体量？
- **多发布面分发断层（`docs/index.json` vs `tarball -w` vs GitHub-only）**：Market Index `format 1` 仅收录 npm 条目、预构建 `tarball`（17.3%）因 pnpm 11 原生构建脚本毒化 profile 而被官方推荐、纯 GitHub 尾部条目在 0009 被大量标为 `noindex`——三条安装与发现通道在可达性、24h 冷却期与更新滞后上如何分化？
- **静态扫描失活与事后人工审核的扩展极限**：当目录增速维持 119–148 条/天，而 `capabilities.json` 停留在 22.7%、HTTP 路由披露全靠维护者人工复核真实安装产物时，哪些安全与质量信号能在不违背 `pr-check` fork-safe 边界的前提下重新自动化？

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
