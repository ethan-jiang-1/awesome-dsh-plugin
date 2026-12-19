# 方法 02 · 锚的两轴:提及、扩散与三层实时快照

> **为什么有这份文档**:2026-11-19 复核发现,③b 的旧口径把"URL 里含 token"当成锚自身,导致 `dsh-hindsight-*` / `dsh-openviking-*` 这类同名衍生被误排除——`openviking` 报 0(实际 3)、`hindsight` 报 2(实际 9)、`better-sidebar` 报 63(实际 64)。这不是数字小错,是把最强的扩散信号静默压掉了。本文固定新口径、记录 0009(2026-12-19)探针硬化规则,并维护全库各数据源的时效表。

## 1. 三层候选,不是三个结论

`delta.py` ③b 按**仓库身份**排除锚自身,再把第三方命中分成两层:

| 层 | 判定 | 例子 | 能说明什么 |
|----|------|------|------------|
| 锚自身 | `repo_key == 锚仓库` | `omdsh-dev/DSH-better-sidebar` | 必须排除;monorepo 的多个子条目都算自身 |
| 同名候选 | 第三方仓库名的最后一段含 token | `All3nCN/dsh-better-sidebar-N23`、`xinspark/dsh-hindsight-studio` | 最像 fork / 同名衍生,但仍可能是无关项目 |
| 描述候选 | 只有 name 字段或描述含 token | `theWoodlc/dsh-xmind-viewer` 描述里提 better-sidebar | 只是"提到",不等于依赖 |

**这三层都是候选,不是采纳。** 同名可能是撞名(如 `auto-memory` 撞 Claude Code 的同名特性),描述可能只是"清理 X 的缓存"或"类似 X"。最终数字必须回到卡内逐条判定,并在卡里写清 `grep` 命令与排除理由。

**0009 `delta.py` 升级**:
- `ANCHORS` 扩至 **22 项**(新增 `dsh-market`、`dsh-im`、`dsh-browser`、`dsh-context`、`ds-bot`),对存在连字符/前缀误报的词使用统一 `TOKEN_PATTERNS` 正则(如 `super[-_]?agent`、`dsh-im(?![a-z])` 排除 `dsh-image*`);
- ③b 输出补全**跨期增量 `(Δ)`** 与本期新增明细行;
- ② 节新增原地改类统计(`recat`:0009 为 5 条);
- ① 节修复 `emerging_new_owners()` 旧版先 `most_common(40)` 截断再滤老作者导致的严重漏算(修掉 0008 把 126 个 ≥2 条新 owner 误报为 25 个的 bug)。

复现:

```sh
python3 _digested/ecosystem/delta.py 9dd2d8e54 edb224dca
python3 -m unittest discover -s _digested/ecosystem -p 'test_*.py'
```

`repo_key()` 处理这些 URL 形态:`/owner/repo`、`/owner/repo#sub`、`/owner/repo/tree/<branch>/sub`、`repo.git`、大小写差异;非 GitHub URL 返回 `None`。回归测试覆盖了这些形态与"同名衍生不得算自身"的用例。

## 2. 提及 → 采纳:卡片负责最后一公里

`_view/03-anchors.md` 与领域册引用扩散数时,必须带三层限定:

1. **口径**:是 `grep -ril` 的命中,还是 `delta.py` 候选分层?
2. **性质**:同名 fork、描述提及、还是代码级依赖/`peerDependencies`?
3. **抽样**:如果只浅克隆了 3 个,就只能说"抽样中 1 个硬依赖",不能说"全量接入"。

对照例(最新 0009 `delta.py` ③b 候选数 + 历史抽样判例):

- `better-sidebar`:0009 第三方候选 **74**(1 同名 + 73 描述,本期 +4);2026-11-18 抽样 3 个(当时 64 候选)→ 1 硬依赖、1 软依赖、1 只提不用。结论是"平台候选",不是"74 个硬接入"。
- `hindsight`:0009 第三方候选 **15**(12 同名 + 3 描述,本期 +1);早先 9 候选卡内判定仅 4 个真实现记忆工具,其余是控制台/生命周期工具。
- `openviking`:0009 第三方候选 **6**(4 同名 + 2 描述,本期 +2)。
- 0009 新纳锚词第三方候选:`dsh-context` **70**(67+3,+4)、`dsh-browser` **51**(48+3,+3)、`dsh-market` **32**(23+9,+5)、`genui` **30**(5+25,+0)、`dsh-im` **29**(16+13,+2)、`superagent` **20**(15+5,+0)。

## 3. 实时快照与三层分层雷达(`live-*.json` / `radar-*.json` / `stars-*.json`)

全量 `fresh_probe.py` 在万级名单下会被对未缓存仓逐个调用 GitHub REST `contents` API(5,000/hr 限额)卡死。2026-11-27 起改为**三层分层采集**,并在 2026-12-19 完成 0009 硬化升级:

| 层 | 脚本与命令 | 覆盖与成本 | 落盘产物 |
|---|---|---|---|
| **Tier 1 · 卡片与存量锚全量** | `python3 _digested/ecosystem/live_probe.py --asof YYYY-MM-DD` | 全部已立卡仓库(**当前 9 册 74 卡**,动态计数以 [`_data/summary.json`](../_data/summary.json) 为准) + 星标边车 Top 80 + 下载边车 Top 40;REST + 单源 `api.npmjs.org` 月下载 | `_snapshots/live-YYYY-MM-DD.json` |
| **Tier 2 · 增量/全库纯 GraphQL 星标** | `python3 _digested/ecosystem/radar_probe.py --delta <old> <new> --asof YYYY-MM-DD` 或 `--full` | 80 仓/批仅取 `stargazerCount/forkCount/createdAt/pushedAt/isArchived/isFork`;扫一期新增(~1,750 仓)约 22 次请求(~20 秒),扫全库(**15,788 仓**)约 198 次请求(~3–4 分钟) | `_snapshots/radar-<old>-to-<new>-YYYY-MM-DD.json` · `_snapshots/stars-YYYY-MM-DD.json` |
| **Tier 3 · 过线新苗子补 npm 下载** | 随 `radar_probe.py --delta` 自动执行(`--star-threshold 30`) | 仅对星标 ≥30 的新增仓回源 `package.json` + `api.npmjs.org` 月下载,把 REST 配额集中在真冒头候选 | 同 `radar-*.json` 内的 `packages` / `ranked` |

**0009(2026-12-19)探针硬化规则**:

1. **包名解析优先级与防污染(`live_probe.py`)**:
   - ① 卡片 frontmatter 显式 `npm:` 字段优先(`npm: none` 表示多子包发行版或非 npm 形态,显式不绑单一包);
   - ② `raw-name-cache.json`(仅单条目仓直接采用;多子包 monorepo 不把字母序首个子包误挂整仓);
   - ③ 回源 `package.json`(支持 `#subpath` 与 `/tree/...` 子路径,跳过 `private: true` 根包,并经 `registry.npmjs.org` 核验归属以防 `openbot`/`nod` 等公共包撞名污染)。
2. **`--asof` 倒填日期护栏(`live_probe.py` & `radar_probe.py`)**:默认禁止 `--asof` 早于当前 UTC 日期(`validate_asof_not_backdated`,仅允许 `--allow-backdate` 显式覆盖),防止倒填快照日期制造 `pushed_at > asof` 的时间悖论;`view_data.py` 同步增加 `future-pushed-at` 异常标记。
3. **双源 vs 单源下载口径隔离**:0009 上游 `probe-downloads.mjs` 已合并 `npmjs.org` + `registry.npmmirror.com` 同窗口 30 天下载量(实测 0 星包因镜像/扫描 bot 中位月下 ~1,100);本目录 `live_probe.py` / `radar_probe.py` **仍采单源 `api.npmjs.org`**。跨处比较线上页面下载数与卡片快照下载数时必须注明口径差异。

**来源启发式打标(`origin`)**:`radar_probe.py` 按仓库 `createdAt` 与 URL 形态自动标记四类来源,防止把老主项目误读为原生新苗子:

- `pre-dsh-host`:仓库创建于 DSH 诞生日(`2026-08-13`)之前,高星大概率属主项目背书;
- `monorepo-subpath`:条目指向仓库子目录(`#` 或 `/tree/`),星标属整个 monorepo;
- `github-fork`:仓库为 GitHub fork;
- `dsh-native`:2026-08-13 后创建的非 fork 独立仓库(仍需读源码核实是否仅包外部服务)。

**引用规则**:

- `view_data.py` 自动选取 `_snapshots/live-*.json` 中最新一份(可用 `--snap` 显式覆盖),按 `resolve_card_npm()` 优先读 frontmatter `npm:`,且 `stale-candidate(>90d)` 相对快照 `asof` 计算;
- 历史边车值一律带 ⚠ 与准确 `checkedAt`;实时值必须标明对应快照的 `asof` 日期与覆盖率;
- 快照未覆盖或 npm 返回 404(`unpublished`)一律记 `—` 或缺口,**不写 0**;
- 单次快照只证明某日截面,趋势仍需两次以上同口径快照对照。

## 4. 时效口径(0009 基线 `edb224dca`,与 `_method/01` 对齐)

| 数据 | 最后完整快照 | 引用时必须写 |
|------|--------------|--------------|
| 结构(条数/类目/owner/标签/HTTP 披露) | 当前 checkout(`census.py` @ `edb224dca`,2026-12-19) | commit + 运行日期(16,390 条 / 15,788 仓) |
| 仓库提交边车 stars / downloads | `stars.json`: 1438×`08-19` + 1×`09-04` + 1×`11-02`;`downloads.json`: 623×`08-19` + 1×`08-25` | ⚠ 冻结地板;当前 join 覆盖 **1,403 / 594**(分母 16,390) |
| 卡片与存量锚实时值(Tier 1) | `live-2026-12-19.json`(2026-12-19) | `asof` + 覆盖率(`136/137` 仓、`57/71` 已发布包,见 `_data/health.md`) + 单源 npmjs |
| 增量新苗子雷达(Tier 2+3) | `radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json` & `radar-9dd2d8e54-to-edb224dca-2026-12-19.json` | `asof` + 覆盖率(0008: `1,567/1,588`,28 ≥30★;0009: `1,746/1,749`,20 ≥30★)+ `origin` 口径 |
| 全库纯 GraphQL 星标(Tier 2 full) | `stars-2026-12-19.json`(2026-12-19) | `asof` + 覆盖率(**15,652/15,788 = 99.1%**) |
| 全量自采 downloads | `snap-2026-09-12.json`(2026-09-12) | ⚠ 历史基线;3,552 名单口径,不可外推 |
| capabilities(提交地板) | `data/capabilities.json`(2026-09-24) | ⚠ 提交地板;覆盖率 **22.7%(3,728/16,390)**(0009 起线上 `/p/` 消费运行态重扫) |

**禁止**:把不同日期的两个数放进同一个"增量"句子;把 `pre-dsh-host` 的老主项目高星写成"DSH 原生爆发";把 `delta.py` 的候选数直接写成"接入数";把上游双源(`npmjs+npmmirror`)下载数与本地单源(`api.npmjs.org`)直接相减。

## 5. 什么时候重跑

- 每次 `_change_log` 同步后:① `census.py` 核分母 → ② `live_probe.py --asof <today>` 刷全部卡片 → ③ `radar_probe.py --delta <old> <new> --asof <today>` 扫本期新增苗子 → ④ `view_data.py` 更新 `_data/` → ⑤ `node _digested/verify.mjs` & `node _digested/check-alignment.mjs`;
- 按需(每隔 2–3 轮或需要重排全库星标时):`radar_probe.py --full --asof <today>` 刷全库纯 GraphQL 星标;
- 只改文案、不动数据的轮次:不重跑,但要在页面顶部保留 `asof`;
- 网络失败:保留旧快照,把失败写进 `coverage.errors`;不要把失败写成 0。
