# Q03 · 无鉴权本地 HTTP 路由的风险面有多大？

> **完整命题**：无鉴权本地 HTTP 路由的风险面有多大？`capabilities.json` 静态扫描塌缩到 22.7%、1,179 条人工披露与 DSH `0.2.3 / 0.3.0` 路由准入演进如何拼出真实风险图？

## 问题

Sync 0009（`main@edb224dca`，2026-12-19，**16,390 条**）在安全观察面上同时出现了三件表面上互相打架的事：

1. **站点首次上线能力审计卡，但数据源已塌缩到五分之一**：`scripts/build-site.mjs:1426-1474` 在 `/p/` 插件详情页渲染了第一方静态能力审计面板（`__P_AUDIT_SECTION__`），消费的却是冻结在 `2026-09-24` 的 `data/capabilities.json`——对当前 16,390 条的覆盖率只剩 **22.7%（3,728 条）**，**77.3%** 的详情页直接显示“未扫描”。
2. **目录人工追加的 HTTP 路由风险披露悄然破千**：维护者绕开 CI 门禁，在 `data/plugins/*.yml` 描述末尾逐条追加本地 HTTP 路由无鉴权风险句，截至 0009 已累计 **1,030 条（`HTTP_NO_CHECK_RE`，6.28%）**，加上 0009 新措辞 `without DSH route admission`（**151 条**，重叠 2 条）去重共 **1,179 条（7.19%）**——甚至覆盖了万星级热门插件。
3. **宿主侧与站点指南同步落地原生准入**：DSH `0.2.3+` / `0.3.0-rc.4` 的 `dsh-host-webserver` 引入原生 `WebRoute.auth`（缺省 `'required'`），`site/guides-content.mjs:810-910` 同步上线《DSH 0.2.3 / 0.3.0 路由准入迁移指南》，成文化 4 种合规写法与 PR 移除披露流程。

真正需要跨专题综合回答的问题是：

- **规模与落点**：这 **1,179 条（7.19%）**无鉴权 HTTP 路由披露分布在哪些类目、哪些年代、包含多少高星插件？
- **两把尺子的盲区关系**：`capabilities.json`（22.7%）与人工 HTTP 披露（7.19%）之间重叠度有多低？为什么不能用 `/p/` 审计卡替代路由风险核查？
- **技术演进与治理缺口**：为什么本机 `127.0.0.1` 路由会构成浏览器跨站风险？为什么 `0.2.2` 会让 `auth: "required"` 静默失效？为什么手写 `Host`/`Origin` 不予豁免，且必须先发 npm `latest` 再提 PR？把静态扫描、目录人工披露、宿主入站准入与 `lever-draw-limit` 的三层监管链拼在一起，真实风险图到底缺哪几块？

## 基线与可复现口径

所有数字均在以下固定基线上现算核验：

- **注册表基线**：`main@edb224dca`（2026-12-19，**16,390 条 / 15,788 唯一仓库**）。
- **人工 HTTP 路由披露两条正则**（在 `data/plugins/*.yml` 合并后的 `description.en + description.zh` 上匹配）：
  1. `census.py:25` `HTTP_NO_CHECK_RE`：`no dsh access check|没有\s*dsh\s*的访问检查|未做\s*dsh\s*权限校验` → **1,030 条（6.28%）**；
  2. 0009 新措辞：`without DSH route admission`（对应中文 `注：注册了未接入 DSH 路由准入的 HTTP 路由。`）→ **151 条（0.92%）**；
  3. 两条均命中：**2 条**（`spdw666/dsh-credit-hub`、`zhaov2012/dsh-minimax-connect`，均属 `model`）→ **并集 1,179 条（7.19%）**。
- **静态能力边车**：[`data/capabilities.json`](../../data/capabilities.json)（扫描器 `dsh-trust-check@0.1.13`，`scannedAt = 2026-09-24`），原始 **3,789 行**（443 条带 `redLines`、346 条 `reads credentials/secrets AND has network access` redLine、61 行孤儿），按 URL join 当前名单 **3,728 / 16,390（22.7%）**（434 条带 `redLines`、342 条 cred+net redLine、395 条能力数组同时含 `credentials`+`network`、473 条零能力）。
- **全量实时星标**：[`_digested/ecosystem/_snapshots/stars-2026-12-19.json`](../../_digested/ecosystem/_snapshots/stars-2026-12-19.json)（15,652 / 15,788 仓 = 99.1%，join 到 1,174 / 1,179 条 HTTP 披露条目）。
- **宿主与指南源码**：[`site/guides-content.mjs`](../../site/guides-content.mjs)（`:810-910`，`dsh-route-admission-and-023-migration`）、[`scripts/build-site.mjs`](../../scripts/build-site.mjs)（`:1426-1474`），以及本地实核的 `@deepseek-ai/dsh@0.3.0-rc.4`（`dsh-host-webserver`、`dsh-client-connection`，审计摘要见 [`_leverage/leverage/lever-draw-limit/01-trust-layers.md`](../../_leverage/leverage/lever-draw-limit/01-trust-layers.md)）。

## 答案

见 [answer.md](answer.md)。
