# Change Log · 上游同步记录

这个目录是整套消化的**核心纪律所在**：每次从 `upstream`(`awesome-dsh-plugin/awesome-dsh-plugin`)同步到本地 `ethan` 分支,都写一条记录,并据此判定哪些既有结论已过期。没有这里,_digested/ 会随上游漂移悄悄烂掉。

## 为什么它是核心

- 它把「研究基线」变成可执行的动作:合入 → 记录 → 判定影响 → 逐专题复核 → 更新覆盖矩阵。
- 「对消化材料的影响」判定表是强制项:**每个专题都要给一句理由**,不许含糊地说"可能有影响"。
- 复核完成后要回写日期与核对点,形成闭环。

```text
_change_log/
├── 00-index.md
├── 0000-baseline.md                    # 研究起点，不是一次同步
├── 0001-5e7dc7eb-to-38976afd.md        # 15 天 / 3213 commits / 2286→3552 条
├── 0002-38976afd-to-c18ba4a0d.md       # 18 天 / 1436 commits / 3552→4392 条
├── 0003-c18ba4a0d-to-4693e5a83.md       # 18 天 / 216 commits / 4392→4489 条
├── 0004-4693e5a83-to-b4d0049a8.md       # 13 天 / 3450 commits / 4489→6704 条 (+2215)
├── 0005-b4d0049a8-to-efe602e7b.md       # 7 天 / 2149 commits / 6704→7924 条 (+1220)
├── 0006-efe602e7b-to-29b3ed46e.md       # 18 天 / 6494 commits / 7924→11744 条 (+3820)
├── 0007-29b3ed46e-to-8f1a1800e.md       # 8 天 / 2431 commits / 11744→13136 条 (+1392)
├── 0008-8f1a1800e-to-9dd2d8e54.md       # 9 天 / 2513 commits / 13136→14730 条 (+1594)
└── 0009-9dd2d8e54-to-edb224dca.md       # 15 天 / 3020 commits / 14730→16390 条 (+1660)
```

编号递增。`0000` 只记录开始消化时的 checkout；同步记录从 `0001` 起。本仓库没有版本号，所以文件名用短 hash 对：`0004-4693e5a83-to-<new>.md`。

> **取数通道(截至 0004)**:每次先 `ls-remote` 探活再 fetch,但**哪个协议当天能用是浮动的**。0004 实测:SSH `ls-remote`(git@github.com)挂死 45 s 以上;https `ls-remote` **秒回**;https fetch 默认 lowSpeed 阈值会因低速失败,tune 后成功:
> ```sh
> git ls-remote https://github.com/awesome-dsh-plugin/awesome-dsh-plugin.git main
> git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=60 fetch --no-tags \
>   https://github.com/awesome-dsh-plugin/awesome-dsh-plugin.git main:refs/remotes/upstream/main
> ```
> 该 fetch 用了约 5 分钟(经 tail 管道时不刷新进度,容易误判成卡死;用 `job_output` 等它结束)。macOS 没有 `timeout` 命令,别指望用它兜底。
>
> **0009 实测**(2026-12-19):同一通道 https fetch 一次成功,`--no-ff` 合入 `1afbefebd`,无冲突。15 天 3020 提交 / 2417 文件(+19754/−3198),其中 `data/plugins/` 2395 文件(A=1779 / D=119 / M=487 / R=10),条目 14730→**16390(+1660 净增,+11.3%;15788 唯一仓)**。上游核心变更集中在五条线:(1) `probe-downloads.mjs` + `download-window.mjs` 合并 `npmjs.org` + `npmmirror` 双源 30 天下载量(`413e53fda`);(2) `build-site.mjs`(1325→1795 行)与 `site/`(顶层 7→11 文件)上线 10 篇双语原创指南、8 个旗舰分类导语、`isIndexablePlugin`(`stars>=15 || dl>=5000`)SEO 门控、AdSense 收窄至原创页与 `/p/` 零广告 + 第一方能力审计卡片、`?stack=` 装机单,同时 `check-site-health.mjs` 改读 `/catalog.json`;(3) `build-site.yml` 补 `screenshots-v1-` 独立缓存(`#22117`);(4) `contributing.md` 补 24h 冷却期与 `allowBuilds`(`#21964`),门禁判据连续第四轮零改动;(5) `#2976` decay 集中清退 −64 死链 / 5 改指(`260a6eefb`)。同轮完成研究工具链全面修复(`census.py` 撇号 bug 终结 0006–0008 "5% 缺中文" 误报、`delta.py` `most_common(40)` 截断修复、`live_probe`/`fresh_probe`/`cardmeta`/`svggen` 与 `check-alignment.mjs`)及三层实时探测全量落盘(`live-2026-12-19`、`radar-0008` 补采、`radar-0009`、`stars-2026-12-19` 99.1%)。
>
> **0008 实测**(2026-12-05):同一通道(https `ls-remote` 秒回 + 调优参数 fetch)一次成功,merge 前二次探活确认 tip 未再移动;`git merge-tree --write-tree` 预检无冲突后 `--no-ff` 合入。9 天 2513 提交,源码侧 13 文件(+805/−49)但有**两个新机制族**:定向探针(`PROBE_TARGET_REPO` 精确刷单仓缓存,`probe-target.mjs` 三分选择 + `check-probe-target.mjs` CI 预检 90%/50% 覆盖率门,probe-npm/readmes 接入)与截图缓存击穿(`screenshot-bust.mjs` ETag→12字符 URL 版本号,治 weserv 一年缓存换图不生效);另 build-site.yml 加 Pages artifact 可见性等待(+69/−21)、pr-check +8 是两个测试步、contributing +40/−10 是门禁文档(判据连续第三轮零改动)。2026-12-19 对 0008 记录做四项勘误(`data/plugins/` 实为 2031 文件 A1626/D32/M363/R10、CI 唯一测试 6→8、新 owner ≥2 条 126、中文描述实为 100.0%)并补采 0008 雷达(1567/1588 仓,28 个 ≥30★);`stars.json` 全文件重写查实为 `260ad6cda` 缩进重排,`screenshots.json` +1 为社区 PR `#18969`。
>
> **0005 实测**:同一套 https `ls-remote` + 调优参数 `fetch` 一次成功(7 天 2149 提交、1535 文件)。这一轮**源码零 diff**——`scripts/`、`site/`、`.github/workflows/`、`package.json` 全未动,变化只有名单(+1281/−61)与 `contributing.md` 一节文档;因此六个机制专题按「无对应 diff」处理,唯一例外是 submission-gates 的文档段。另:`census.py` 增加了 JSON-in-.yml 回退(本轮 2 条新条目实际是 JSON),否则分母会静默少 2。
>
> **0006 实测**(2026-11-18):同一通道(https `ls-remote` 秒回 + 调优参数 fetch 后台跑)再次一次成功。18 天 6494 提交,与 0005 相反,**源码有实质 diff**:新增 Release 探针家族(`probe-releases.mjs`、`lib/release-manifest.mjs`、`lib/github-statistics.mjs`,probe-stars 重写为批量 GraphQL),`lib/terms.mjs` 增 slugHref 二次编码,`build-site.yml` 修 downloads 缓存回写。`census.py` 又修两处解析(折叠标量、整文件缩进;同类问题第四次),修后 11744 条 0 失败。另注意:上游根目录混入 3 个散落的 plugin yml(合并失误的垃圾文件)。

## 每条 sync 记录的固定结构

```markdown
# 同步 NNNN:`<from-short>` → `<to-short>`

**日期**:YYYY-MM-DD
**upstream**:`awesome-dsh-plugin/awesome-dsh-plugin` `main`
**from**:<full-hash>(合并前 ethan 所对齐的 upstream tip)
**to**:<full-hash>(本次合入后的 upstream tip)
**提交数量**:N(git rev-list --count from..to,能数清时)
**工作树**:files / +行 / −行(git diff --stat 汇总)
**合入方式**:merge 命令、merge commit、有无冲突、研究目录是否保留完好

## 核心变更
一段叙述 + 按主题归类表(| 主题 | PR | 落点 |),末尾给源码侧主要落点清单。

## 对消化材料的影响
| 专题 | 判定 | 原因 |
判定只许取值:「需复核」/「已核验」/「无对应 diff」,必须每专题一行。
```

## 每次 sync 的维护动作(缺一不可)

1. 在本目录新增一条记录,按上面结构写全。
2. 更新 [`../00-index.md`](../00-index.md) 顶部的产品源码审计基线。
3. 按「对消化材料的影响」表,在 [`../_coverage/00-index.md`](../_coverage/00-index.md) 将受影响专题改回「需复核」;完成源码复核后再更新其最近核验 commit。若上游同步删除研究目录,先从合并前研究分支恢复本地材料,不得把它当作 upstream 内容接受。
4. 复核 `_faq_on_digested/` 中受波及的答案。
5. 运行 `node _digested/verify.mjs`。

复核完成后,在当条记录末尾回写一行:复核日期 + 核对到的短 hash。
