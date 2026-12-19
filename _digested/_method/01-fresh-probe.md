# 方法 01 · fresh_probe 数据管线(历史全量下载/星标自采与快照总目)

> **定位更新(2026-11-27 起,0009 核对)**:随着名单从 3,552 条涨到 **16,390** 条,全量逐仓调 GitHub REST `contents` API 读 `package.json` 会直接撞穿 5,000/hr 限额。因此**日常同步与实时截面已切换为三层分层探针(`live_probe.py` + `radar_probe.py`,详见 [`02-anchor-metrics.md`](02-anchor-metrics.md))**;本文保留 [`fresh_probe.py`](../ecosystem/fresh_probe.py) 的七个实踩坑位、**2026-12-19 的五处脚本修复**,以及 `_digested/ecosystem/_snapshots/` 下全部历史与分层快照的总目。
> 首次跑通:2026-09-12,基线 `main@38976afd`。总纲见 [`00-index.md`](00-index.md)。

## 1. 数据源层级(重要程度递增)

| 源 | 新鲜度 | 问题 | 用途 |
|----|--------|------|------|
| 仓库边车 `data/downloads.json` 等 | **冻结地板**(0009 实测:`downloads.json` 624 行的 `checkedAt` 为 **623 行 `2026-08-19` + 1 行 `2026-08-25`**,无 `start/end`,join 594/16390;`stars.json` 1440 行为 **1438 行 `2026-08-19` + 1 行 `2026-09-04` + 1 行 `2026-11-02`**,join 1403/16390) | 真实数据活在 Actions cache,仓库里的是提交地板 | 只看历史锚点与覆盖率参照 |
| `dsh-plugin-catalog` npm 包 | 每夜 | 曾停更(09-08 后,#3512 型故障);0009 起上游运行态合并 `npmmirror` 下载且受镜像 bot 噪声影响 | 备用基线,早期转储见 `_snapshots/catalog-*.json` |
| **全量自采 `fresh_probe.py`** | 历史完整截面 **2026-09-12**(3552 条) | 16k 规模下首轮 REST 包名回源撞穿 5,000/hr 限额 | 历史全量下载归因/转化率基线 |
| **三层分层探针(`live_probe.py` + `radar_probe.py`)** | **实时(2026-12-19 已全量刷新)** | 全库 GraphQL 星标(99.1%)+ Tier 1/3 单源 `api.npmjs.org` 月下载;不产出全库 16k 规模下载分布 | **当前主数据源**(详见 [02-anchor-metrics](02-anchor-metrics.md)) |

## 2. 本机网络环境约束(2026-09-12 实测,换机器需重测)

| 通道 | 状态 | 对策 |
|------|------|------|
| `git fetch` https | 0001 时挂死,0004–0009 调优后恢复 | 先 `ls-remote` 探活,https 带 `-c http.lowSpeedLimit=1000 -c http.lowSpeedTime=60`(见 [`_change_log/00-index`](../_change_log/00-index.md)) |
| `raw.githubusercontent.com` | 早期曾不可达(000) | npm 包名经 `api.github.com/contents` 取 `package.json` |
| `api.github.com` / `gh api` | 通(gh CLI 已认证,5000/hr) | GraphQL 星标(80 仓/批)、REST 仓信息与 contents API 都走它 |
| `api.npmjs.org` / `registry.npmjs.org` | 通,无鉴权 | 单源 30 天下载量、包名归属校验 |

## 3. 七个坑与对策(脚本内的不变量)

### 坑 1:npm 包名不在注册表里
yml 只有 GitHub URL;npm 名要解析。层级:上一份快照的 npm 名(已验证)> catalog 的 npm 字段(上游 probe 亲自解析,视为可信)> repo 的 `package.json` `"name"`(monorepo 条目取子路径;URL 有 `#sub` 与 `/tree/<branch>/sub` 两种形态,**都要处理**)。回源结果写 `_snapshots/raw-name-cache.json`(含 null),避免重复烧 contents 配额。

### 坑 2:包名撞名 → 别人的下载量记到我们头上
repo 叫 `Nicercz007-cloud/schedule` 的条目,package.json 里 name 是公共包 `schedule`(月下载 48 亿级)——不校验就凭空多出 16 万"下载"。
**对策**:`validate_names` 每轮对全部"回源/缓存来源"的名字跑 registry 元数据校验:
- 元数据 repository 指向同一 owner → 通过(注意 `github.com:` 冒号形态);
- 元数据没写 repository 但名字含 `dsh` → 通过(名字出自 repo 自己的 package.json,特异性足够);
- 其余(404 未发布、指向他人仓)→ 丢弃,标 npm 不可归因。

### 坑 3:未发布 ≠ 异常
**2026-09-12 实测 3552 条里有 npm 名 2780,其中 772 条(22%)未发布到 npm,另约 222 条因名字撞名被弃用——两者合计 994 条(28%)不可归因**——这是生态真实属性(github/tarball 安装通道),不是 bug。但它们必须**退出增量统计**,否则会制造 d0>0→d1=0 的假负增量污染类目流向。

> **0002 勘误**:旧版曾把 994 与 22% 写在一起(994/3552 实为 28%,22% 只属于 772 这个子集),03-growth-maturity §4 已同步更正。

### 坑 4:GraphQL 批量里混入坏 alias 会全军覆没
`repository(owner,name)` 的 name 带子路径(`/tree/...` 未剥净)或非法字符 → 该 alias NOT_FOUND 或语法错 → **gh 以 rc=1 退出,即使其余 79 个都成功**。对策:rc!=0 也解析 stdout 的 `data`(失败 alias 为 null,成功的照常取);repo 归一并做合法标识符正则过滤后按仓去重,结果回填同仓全部条目。批量 80 alias/批。

### 坑 5:基线时序
"今天的快照"写盘后才出报告——若报告时才选基线,会选中刚写的自己(全 0 增量)。对策:main() 一进来就把基线定死(上一份 `snap-*.json`,否则最近一份 `catalog-*.json`)。

### 坑 6:npmjs 限流的"静默零"(上游自己都栽过)
`api.npmjs.org` 约 40 个单独请求就限流,429 秒拒。若不重试,**scoped 包逐个并发请求会大面积静默变 0**——上游 `probe-downloads.mjs` 注释记载 94/134 个 scoped 包曾因此连续数天空返回。对策:`_get_json` 对 429/5xx 指数退避重试(1s 起,×2,至多 6 次,尊重 `retry-after`),404 才视为"包不存在"(返回 None,语义上等于未发布,不是失败);scoped 低并发(3)即可。

### 坑 7:长尾回源的"静默杀手"与"未知被固化成否定"(0002 新增)
条目涨到 4392 后首次回源 942 条时踩出的六类问题:
- **(a) `http.client.RemoteDisconnected`**:`ConnectionResetError` 子类,非 `URLError`;
- **(b) `http.client.IncompleteRead`**:`HTTPException` 子类,既非 `OSError` 也非 `ValueError`;
- **(c) "未知"被写进缓存**:回源失败不得 `cache[u] = None`,失败不写缓存、下轮自动重试;
- **(d) 缓存仅整轮落盘**:改为每 200 条增量落盘;
- **(e) `urlopen(timeout=…)` 管不到 DNS 卡死**:在 worker 内部加 daemon 线程调用级硬期限;
- **(f) 校验阶段预算控制**:`VALIDATE_DEADLINE_S=60` + `VALIDATE_BUDGET_S=1800`,预算用尽退回保守规则。

### 2026-12-19 (0009) `fresh_probe.py` 五处隐性缺陷修复
在 0009 全面对齐审计中,核对 [`fresh_probe.py`](../ecosystem/fresh_probe.py) 源码发现并修复五处潜伏 bug:
1. `raw_npm_name()` 补捕 `http.client.HTTPException`(此前仅在 `_get_json` 补捕,`raw_npm_name` 漏捕 `IncompleteRead`);
2. `validate_names()` 把 `good = False` 从循环外挪回每个 `u` 内部(修掉同包名下前一条通过后向后续不同 owner URL 泄漏 `good = True` 的串染 bug);
3. `validate_names()` 预算耗尽时立即对 `pending` 剩余项执行保守回退并 `break`(此前只跳过当前 future 仍阻塞在 `as_completed`),同时将 `VALIDATE_WORKERS` 由 10 降为 6 减缓 registry 超时;
4. `fetch_downloads()` 将 `by_name` 改为 `name -> list[url]`(防止多条目共享同一 npm 包时互相覆盖),且对缺失/失败响应不再写 `0`,主输出改用 `dl.get(e["url"])` 输出 `None`(严格贯彻「未知 ≠ 0」);
5. `fetch_stars()` 增加 `^[A-Za-z0-9_.-]+$` 标识符校验,防止畸形 URL 破坏整批 GraphQL 查询。

### 环境可用性本身是数据源的一部分
2026-09-30 采集部分跑通(包名回源与星标 99.8% 成功,npm 下载端点超时未落盘)确立了铁律:**引用任何自采数字必须同时注明采样日期、覆盖率与跑通范围**。

## 4. 运行方式与分流建议

```sh
# 日常同步首选三层分层探针(见 _method/02):
python3 _digested/ecosystem/live_probe.py --asof 2026-12-19
python3 _digested/ecosystem/radar_probe.py --delta 9dd2d8e54 edb224dca --asof 2026-12-19
python3 _digested/ecosystem/radar_probe.py --full --asof 2026-12-19

# 仅在确需全量 npm 归因/下载快照且网络与 REST 配额充足时再跑 fresh_probe:
python3 _digested/ecosystem/fresh_probe.py            # 采集 + 打印增量报告
python3 _digested/ecosystem/fresh_probe.py --quiet    # 只采集
```

- 依赖:`gh auth login` 已完成;Python 3 标准库。
- 规模约束:当前名单 **16,390 条 / 15,788 唯一仓**(`raw-name-cache.json` 仅缓存早期数千条),重跑全量 `fresh_probe.py` 需跨数小时分窗口消耗 GitHub REST 配额;日常研究请坚持使用三层分层探针。

## 5. 快照目录(`_digested/ecosystem/_snapshots/`)

| 文件 | 层级 / 来源 | 覆盖与说明 |
|------|-------------|------------|
| `catalog-2026-08-25.json` / `catalog-2026-09-07.json` | 上游 npm catalog 转储 | 早期历史锚点(上游发布曾停更故存档) |
| `snap-2026-09-12.json` | `fresh_probe.py` 全量 | **最后一份全量 npm 下载 + 星标快照**(3552 条基线:npm 可归因 2558 / 有下载 1778 / stars 3540) |
| `stars-2026-09-30.json` | `fresh_probe.py` 星标 | 0002 全库星标快照(4385/4392 = 99.8%,无下载) |
| `live-2026-11-19.json` | Tier 1 `live_probe.py` | 首批卡片与头部锚实时快照(107/108 仓,39/52 包) |
| `live-2026-11-27.json` | Tier 1 `live_probe.py` | 0007 对齐实时快照(124/125 仓,47/66 包) |
| `live-2026-12-05.json` | Tier 1 `live_probe.py` | 0008 对齐实时快照(126/128 仓,51/68 包) |
| **`live-2026-12-19.json`** | **Tier 1 `live_probe.py`** | **0009 最新 74 卡与头部锚实时快照(136/137 仓,57/71 已发布包,13 未发布,非卡 1 处 404 / 1 处 429)** |
| `radar-29b3ed46e-to-8f1a1800e-2026-11-27.json` | Tier 2+3 `radar_probe.py` | 0007 增量雷达(1387/1395 仓,16 个 ≥30★,11 已发包) |
| **`radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json`** | **Tier 2+3 `radar_probe.py`** | **0008 增量雷达补采(1567/1588 仓 = 98.7%,28 个 ≥30★,20 已发包)** |
| **`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`** | **Tier 2+3 `radar_probe.py`** | **0009 增量雷达(1746/1749 仓 = 99.8%,20 个 ≥30★,13 已发包)** |
| `stars-2026-11-27.json` | Tier 2 full `radar_probe.py` | 0007 全库纯 GraphQL 星标(12501/12636 唯一仓 = 98.9%,13136 条基线) |
| **`stars-2026-12-19.json`** | **Tier 2 full `radar_probe.py`** | **0009 最新全库纯 GraphQL 星标(15652/15788 唯一仓 = 99.1%,16390 条基线)** |
| `raw-name-cache.json` | 回源包名缓存 | URL → npm 名(含 null,避免重复烧 contents 配额;失败不写缓存) |

## 6. 历轮采集记录(0001 → 0009)

- **0001(2026-09-12,3552 条)**:`fresh_probe.py` 完整跑通。npm 可归因 2558/3552(72%),不可归因 994(28% = 未发布 772 + 撞名弃用约 222);stars 3540/3552;有下载 1778(50%),双无 349(10%)。09-07 → 09-12 五日增量总量 532 万 → 569 万(+7%)。
- **0002(2026-09-30,4392 条)**:`fresh_probe.py` 部分跑通。包名回源 942 条完成(可归因 3387/4392 = 77.1%);GraphQL 星标重跑覆盖 4385/4392(99.8%,首次 86.4% → 复跑 99.8% 留下"低覆盖必复跑"教训);npm 下载端点超时未落盘。
- **0003(4489 条) / 0004(6704 条) / 0005(7924 条) / 0006(11744 条)**:未跑全量 `fresh_probe.py`;2026-11-19 首建 Tier 1 `live_probe.py` 产出 `live-2026-11-19.json`(107/108 仓)。
- **0007(2026-11-27,13136 条)**:正式启用三层分层管线——`live-2026-11-27.json`(124/125 仓)、`radar-29b3ed46e-to-8f1a1800e-2026-11-27.json`(1387/1395 仓,16 个 ≥30★)、`stars-2026-11-27.json`(12501/12636 唯一仓 = 98.9%)。
- **0008(2026-12-05,14730 条)**:刷新 `live-2026-12-05.json`(126/128 仓);当期未跑 0008 增量雷达(已于 2026-12-19 补采)。
- **0009(2026-12-19,16390 条 / 15788 唯一仓)**:三层探针**全量跑通并补齐 0008 雷达**——`live-2026-12-19.json`(136/137 仓,57/71 已发布包,74 张单卡零缺失)、`radar-8f1a1800e-to-9dd2d8e54-2026-12-19.json`(1567/1588 仓,28 个 ≥30★)、`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`(1746/1749 仓,20 个 ≥30★)、`stars-2026-12-19.json`(15652/15788 唯一仓 = **99.1%**,中位 1★,0★ 41.7%,≤5★ 85.0%,≥100★ 344 仓,≥1000★ 76 仓,archived 97)。全量 16k 规模 npm 月下载继续以 2026-09-12 为历史基线,不与 Tier 1/3 局部实时下载混同。
