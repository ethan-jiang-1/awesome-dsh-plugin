# ① emerging — 什么冒出来了

> **本期区间**:`8f1a1800e`(2026-11-25,13136 条)→ `9dd2d8e54`(2026-12-04,14730 条),9 天净 **+1594**(文件级新增 1636 / 删除 42)。
> **实时雷达**:**本期未重采**(0008 轻量重建口径)——新增 1636 仓的星标/下载未探,11-27 雷达(`radar-29b3ed46e-to-8f1a1800e-2026-11-27.json`,覆盖 0007 波 99.4%)仍是最新实测;**本期"新苗子榜"因此空缺**,下文只给注册表结构信号。
> **复现**:`python3 _digested/ecosystem/delta.py 8f1a1800e 9dd2d8e54`(已跑)+ `python3 _digested/ecosystem/radar_probe.py --delta 8f1a1800e 9dd2d8e54 --asof <date>`(未跑,补采后回填)。

## 一屏答案

1. **声量盲区先声明**:本期 1636 个新增仓暂无任何实测星标/下载(delta ③ 各类"新增头部"全空是**采集缺口**,不是"没有新锚");0007 波三大新苗子(`dsh-workflow-lite` 308★、`polymarket-proxy` 160★、`HiSeax/dsh-windows-superagent` 138★,见 2026-11-27 雷达)仍是最新实测,本轮未重测。补采雷达是下轮第一优先。
2. **新作者群体(本期最值得看的信号)**:**971 个全新 owner**,其中 **25 个**一进来就 ≥2 条。头部三案各异:`jj55582498-ship-it` 一人 **fun×21 同类刷屏**(单账号单类目 21 条,是本期最像模板化批量投稿的信号,下轮应抽样其账号年龄与脚手架相似度);`leecyno1` 15 条里 **workflow×13** 全是 `newma-*` 金融分析系列(一套仓拆多条目);`maburykh-gif` 15 条里 **model×9** 全是俄区网关模型包(`polza/gptunnel/bothub/chadgpt…` 同构系列);`lukstei` 12 条是 `dsh-client-*` 客户端套件(pwa/kanban/notify/split-view 等 12 包)。**四种批量形态各代表一种投稿套路**,比上一期的多线散投更集中。
3. **标签增速**:浏览器自动化 **+434(连续第三期增量第一)**,其次是文档/写作输出(+223)、任务/项目管理(+205)、安全/权限(+193)、桌面集成(+186)。

## 新 owner 榜(本期首见、新增 ≥2 条,Top 12)

| owner | 新增条目 | 主要落点类目 | 形态判读 |
|-------|---------|--------------|----------|
| jj55582498-ship-it | **21** | **fun×21** | 单类目刷屏,批量投稿嫌疑最重,待抽样 |
| leecyno1 | 15 | workflow×13, session×1, ui×1 | `newma-*` 金融分析系列(一套仓拆多卡) |
| maburykh-gif | 15 | model×9, security×2, memory×1 | 俄区网关模型包系列(polza/gptunnel/bothub…同构) |
| lukstei | 12 | ui×3, dev×2, workflow×2 | `dsh-client-*` 12 包客户端套件 |
| 16bh | 11 | workflow×3, fun×3, ui×2 | 多线散投 |
| skyrocks | 11 | usage×4, notify×2, session×2 | 配额/统计工具群 |
| maxisoft-git | 10 | dev×2, memory×1, tools×1 | 多线散投 |
| Aily-DSH | 6 | usage×2, ui×2, workflow×1 | 小套件 |
| 550AW | 5 | tools×2, session×1, ui×1 | 多线散投 |
| JYXxXYXxX | 5 | model×5 | 单类目小刷屏 |
| gpboyer2 / zws20070309 | 各 5 | session×2+workflow×2 / ui+workflow+skill | 多线散投 |

(完整 25 名 ≥2 条;其余 **946 个**是单条新 owner——长尾仍是单件试水。上期 8 天 819 个新 owner,本期 9 天 971 个,密度持平。)

## 标签增长(34 组中增量 Top 15)

| 标签 | 上期 → 本期 | 增量 |
|------|------------|------|
| 浏览器自动化 | 1238 → 1672 | **+434(连续第三期增量第一)** |
| 文档/写作输出 | 1398 → 1621 | +223 |
| 任务/项目管理 | 1569 → 1774 | +205 |
| 安全/权限 | 1684 → 1877 | +193 |
| 桌面集成 | 1789 → 1975 | +186 |
| 用量/成本监控 | 1280 → 1410 | +130 |
| RAG/知识库 | 994 → 1109 | +115 |
| 上下文/会话工程 | 969 → 1076 | +107 |
| 主题美化 | 877 → 970 | +93 |
| 模型聚合/路由 | 765 → 845 | +80 |
| MCP 协议 | 586 → 666 | +80 |
| 数据/DB | 450 → 527 | +77 |
| 终端/命令行 | 685 → 755 | +70 |
| 视频 | 429 → 495 | +66 |
| Git/DevOps | 382 → 444 | +62 |

**读法**:浏览器自动化连续第三期是增量最大的标签(+450 → +357 → **+434**),本期还**加速**了;文档/写作输出与任务/项目管理次席互换。全表 34 组命中 **10994/14730(74.6%)**。

**口径提醒**:标签是描述文本的正则命中,不是技术采用的实测;标签表有已知误报史(见 [ecosystem/02](../ecosystem/02-tech-landscape.md) 方法注记),本轮未对 Top 标签做精度抽样。引用"某标签涨了多少"时,把它当"描述里这样写的条目变多了",不要当"采用该技术的插件变多了"。

**本期遗留**:① 0008 波雷达未采,新苗子榜空缺;② 四种批量投稿形态(单类目刷屏/一套仓拆多卡/同构系列/客户端套件)值得下轮做一次账号年龄与脚手架相似度抽样;③ 上期(0007 波)原生新苗子的卡面核实(`dsh-workflow-lite` 等仍无 ★★★ 卡)延续欠账。

## 0008 补充实测(2026-12-05,gh api 定向探 28 仓)

轻量重建不含雷达,但对新 owner 榜头部与机构入场仓做了定向星标/版本实测,得出**三高名单**(型号多 + 版本新 + 评价高):

| 仓 | 实测星标 | 版本/节奏 | 已 action |
|----|--------|-----------|----------|
| `yikart/AiToEarn` | **29,096★ / 4,985f** | push 12-04;本轮 packages/→skills/ 形态迁移 | **已立卡 ★★★**([integration-bridge/02](../view_tools/integration-bridge/02-aitoearn.md)) |
| `ECNU/EduWork` | 476★ / 60f | v0.4.15(12-02)近按日发版;12 子包跨 9 类 | 已立卡 ★★([replace-shell/03](../view_ui/replace-shell/03-eduwork.md),教育发行版) |
| `omnimux-ai/omnimux-client` | 175★ / 6f | v2.0.29(12-05)按日发版;3 子包 | 已立卡 ★★([replace-shell/04](../view_ui/replace-shell/04-omnimux.md),电商视频发行版) |
| `liyupi/vibefather` + `liyupi/memecub` | 44★ + 40★ | skill×2,无 release(git 直装) | 知名技术 UP 主带粉入场,候补观察 |
| `baidu/aiqicha-dsh-mcp-oauth`(+legal/tender 变体) | 0★ | 12-02 建,OAuth 远程 MCP | **百度官方 org 首投**,待孵(integration-bridge README) |
| `qiniu/dsh-agentapi` | 4★ | 12-02 push | 七牛云 org 入场,观察 |

**反向验证**:新 owner 榜上的量贩家族(leecyno1×15 / maburykh-gif×15 / lukstei×12 / dingchenhui0618-arch×14 / skyrocks×11 / maxisoft-git×10 / yangdw2024×9)实测**全员 ≤1★**——"型号多"与"评价高"在 0008 波完全脱钩,批量投稿形态 ≠ 值得关注的产品。另:`mochi-fish/dsh-fish`(fun,由 ssamurias 改名迁移)上表即 404,死链候选待 decay 抓取。
