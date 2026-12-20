# A03 · 1,179 条人工披露与 22.7% 冻结扫描：拼出本地 HTTP 路由的真实风险图

> 基线：`main@edb224dca`（2026-12-19，16,390 条）· `stars-2026-12-19.json`（99.1%）· DSH `0.3.0-rc.4` · 口径见 [question.md](question.md)

你以为本地插件只监听 `127.0.0.1` 就高枕无忧？或者在路由上补一行 `auth: "required"` 就能安心睡觉？**真实情况是：浏览器的任意标签页都能打到未受准入保护的回环端点，`DSH 0.2.2` 还会把 `WebRoute.auth` 静默忽略；更糟的是，静态能力扫描覆盖率已跌至 22.7%，1,179 条人工披露的风险插件里 98.22% 都在它的盲区之外。**

![两把尺子正交盲区与回环跨站攻击图](./figures/risk-blindspot-and-attack.svg)

## 一句话总答案

**真实风险图无法从任何单一面板读出**：冻结在 `2026-09-24` 的静态能力扫描（`data/capabilities.json`）覆盖率已塌缩至 **22.7%（3,728 / 16,390）**，且能力模型本身不检测本机 HTTP 路由鉴权；维护者事后人工审核写进 YAML 的 **1,179 条（7.19%）**无鉴权 HTTP 路由披露中，有 **98.22%（1,158 条）完全落在静态扫描盲区之外**（重叠仅 **21 条 = 1.78%**）。真正把本地回环跨站调用关死的是 DSH `0.2.3+ / 0.3.0` 宿主层 `dsh-host-webserver` 默认 `auth: 'required'`，但在 `0.2.2` 旧版兼容窗口与 npm `latest` 发版断层里，人工披露与四类合规迁移模式仍是唯一的落地防线。

> 核验源码锚点：`site/guides-content.mjs:810-910` · `scripts/build-site.mjs:1426-1474`。

---

## 1. 风险面到底有多大：1,179 条人工披露的全量拆解

在 `main@edb224dca` 的 16,390 条中，命中 `census.py` `HTTP_NO_CHECK_RE`（`"no DSH access check"` / `"没有 DSH 的访问检查"`）的有 **1,030 条（6.28%）**，命中 0009 新措辞 `"without DSH route admission"` 的有 **151 条（0.92%）**，两者重叠 **2 条**（`spdw666/dsh-credit-hub`、`zhaov2012/dsh-minimax-connect`），去重并集为 **1,179 条（7.19%）**——平均每 14 个收录插件里就有 1 个明确披露了未受 DSH 准入保护的本地 HTTP 路由。

### 1.1 按官方 23 类分布（总量 vs 渗透率）

| 官方类目 | 披露并集 | 旧措辞 (`no_check`) | 0009 新措辞 (`no_admit`) | 类目总数 | **类内渗透率** | 典型成因 |
|---|---:|---:|---:|---:|---:|---|
| `ui` | **213** | 183 | 30 | 3,274 | 6.51% | 自定义面板/侧栏后端 API 与配置接口 |
| `tools` | **177** | 164 | 13 | 2,408 | 7.35% | 本地桥接工具、桌面控制与文件服务 |
| `session` | **101** | 82 | 19 | 1,293 | 7.81% | 会话导出/管理/历史查询接口 |
| `workflow` | **94** | 82 | 12 | 1,074 | 8.75% | 看板、调度器与多 agent 状态 API |
| `model` | **77** | 66 | 13 | 829 | **9.29%** | 模型代理、额度看板与 OAuth/回调路由 |
| `usage` | **64** | 60 | 4 | 854 | 7.49% | 余额/账本统计面板 HTTP 后端 |
| `dev` | **53** | 43 | 10 | 886 | 5.98% | 调试、可观测性与开发工作台路由 |
| `fun` | **51** | 45 | 6 | 543 | **9.39%** | 桌宠/互动前端资源与状态读写路由 |
| `memory` | **48** | 42 | 6 | 667 | 7.20% | 知识库浏览、图谱与检索 Web API |
| `theme` | **42** | 33 | 9 | 586 | 7.17% | 动态壁纸/资产上传与主题切换接口 |
| `docs` | **40** | 36 | 4 | 341 | **11.73%** | 文档渲染、本地预览与导出服务 |
| `notify` | **27** | 26 | 1 | 504 | 5.36% | 推送配置与 IM 桥管理接口 |
| `remote` | **27** | 25 | 2 | 446 | 6.05% | 远程控制、A2A 与隧道管理路由 |
| `security` | **27** | 21 | 6 | 425 | 6.35% | 审计面板与规则配置页（自指悖论） |
| `identity` | **23** | 20 | 3 | 192 | **11.98%** | OIDC/企业连接/账号配置路由（**渗透率 #1**） |
| `skill` | **21** | 18 | 3 | 596 | 3.52% | 纯 prompt 技能包极少开 HTTP 服务 |
| `voice` | **19** | 19 | 0 | 238 | 7.98% | 本地 TTS/ASR 音频流代理路由 |
| `vision` | **17** | 15 | 2 | 277 | 6.14% | 图像生成/桥接预览路由 |
| `agi` | **16** | 16 | 0 | 139 | **11.51%** | 自主代理控制面与世界状态接口 |
| `browser` | **15** | 15 | 0 | 297 | 5.05% | 浏览器桥接状态与控制路由 |
| `git` | **14** | 9 | 5 | 243 | 5.76% | Git 面板与 worktree 视图后端 |
| `market` | **12** | 10 | 2 | 187 | 6.42% | 商店/缓存索引本地 API |
| `wsl` | **1** | 0 | 1 | 91 | 1.10% | 纯 CLI/环境桥基本不注册 Web 路由 |
| **合计** | **1,179** | **1,030** | **151** | **16,390** | **7.19%** | 前六类占 61.6%（726/1,179）；重叠 2 条在 `model` |

四条高价值结构观察：

1. **高渗透率集中在“管身份、管模型、管面板、管文档”的四类高危面**：渗透率前五是 `identity`（**11.98%**）、`docs`（**11.73%**）、`agi`（**11.51%**）、`fun`（**9.39%**）、`model`（**9.29%**）；而 `security` 自身也有 **27 / 425（6.35%）** 带着无鉴权 HTTP 路由披露——即标榜治理安全的插件同样会漏掉入站鉴权。
2. **时间上高度集中于 2026-11 与 12 月**：按 `git log --diff-filter=A` 追溯首录月份，1,179 条分布在 `2026-08`（9）、`2026-09`（15）、`2026-10`（36）→ **`2026-11`（641）**、**`2026-12` 截至 19 日（462）**（另有 16 条首录不可定位）——**93.6%（1,103 条）发生在 11–12 月**。尤其 0009 新措辞 `without DSH route admission`（151 条）中 **124 条（82.1%）**落于 12 月，准确对应 DSH 0.2.3 路由准入上线后的审核口径升级。
3. **头部万星/千星插件同样暴露，高星 ≠ 做好了鉴权**：在 `stars-2026-12-19.json` 可对齐的 1,174 条中，包含 **12 条 ≥100★、3 条 ≥1,000★** 插件：
   - `elysia395/dsh-wallpaper-engine`（**10,216★**，`theme`，`no_admit`，全局 #15 / 原生 #4）；
   - `PC2005-cloud/dsh-pet#dsh-pet`（**7,322★**，`fun`，`no_check`，全局 #19 / 原生 #7）；
   - `loopx-project/loopx#dsh-loopx-plugin`（**6,876★**，`workflow`，`no_check`）；
   - 以及 `chenkezhen480/dsh-world`（667★）、`savinglighting/dsh-sd-bridge-guard`（284★）、`oriliz/dsh-mcp-apps-host`（219★）、`topmindspace/dsh-super-kanban`（194★）、`NightFrost42/dsh-compaction-weave`（153★）、`lishize20040802-rgb/dsh-deep-ptc-mode`（131★）、`zexadev/dsh-tether`（122★）、`byteuser1977/ColaMD-themes`（105★）、`LJL454/dsh-computer-use`（104★）。
   - 我们在 Q02 深读过的 [`DASHAN-0079/dsh-superagent-adapt`](../02_superagent-dependents/lines/04-adapt-fork.md)（为了绕过 0.2.2-rc.3 503 显式声明 `auth: 'anonymous'`）与 [`NelsonLongXiang/dsh-open-a2a-net`](../02_superagent-dependents/lines/06-vendored-engine-a2a.md)（Sync 0008 追加路由披露）也是典型活样本。
4. **交付元数据更完整但并不代表更安全**：这 1,179 条的 `icon` 率高达 **38.1%（448）**、`tarball` 率 **20.2%（237）**，均高于全库均值（21.4% / 17.3%）——正因为它们大多是近期上架、带完整 Web UI 面板的现代插件。

---

## 2. 为什么两把尺子几乎彼此看不见：`capabilities.json`（22.7%）vs 人工披露（7.19%）

把 `data/capabilities.json` 与 1,179 条人工 HTTP 路由披露做精确 URL 交叉，结果极其震撼：

| 交叉指标 | 数值 | 占比 |
|---|---:|---:|
| `data/capabilities.json` 覆盖当前目录（冻结于 `2026-09-24`） | **3,728 / 16,390**（原始 3,789 行，61 孤儿） | **22.7%**（较 0002 的 87.5% 塌缩 64.8pp） |
| `capabilities.json` 中带 `redLines` / `cred+net` redLine | 原始 **443 / 346** · join **434 / 342**（caps 数组 cred+net **395**） | join 中 11.6% 带 redLine |
| 1,179 条 HTTP 无鉴权披露中**也在 `capabilities.json` 里** | **仅 21 条** | **1.78%** |
| 1,179 条 HTTP 无鉴权披露中**完全不在 `capabilities.json` 里** | **1,158 条** | **98.22%** |
| 上述 21 条交集在 `capabilities.json` 中的告警检出 | `redLines` 仅 **1 条** · 零能力 **1 条** · `fs-write 17` / `network 16` / `shell 15` / `credentials 1` | 即使被扫到，**95% 不触发 redLine** |

造成 **98.22% 盲区**的原因是**时间断层 + 能力模型断层**的双重叠加：

1. **时间断层（覆盖率 87.5% → 22.7%）**：`data/capabilities.json` 自 `2026-09-24`（`dsh-trust-check@0.1.13`）后未再增量重扫（详见 [`_digested/ecosystem/02-tech-landscape.md`](../../_digested/ecosystem/02-tech-landscape.md) 与 [A01 data-notes](../01_ecosystem-distribution/data-notes.md)），而 93.6% 的 HTTP 路由披露条目入库于 11–12 月。
2. **模型断层（静态出站面 ≠ 本机入站面）**：`dsh-trust-check` 的 10 项静态标签（`fs-read/fs-write/env/network/shell/credentials/llm/dynamic-code/host-runtime/subagent`）测的是“插件代码自己对外碰了什么”，**完全不建模 `ctx.webServer.register(...)` 是否接入 `connection.requestRejection` / `admit` 或 `engines.dsh >= 0.2.3`**。所以哪怕某条插件恰好落在 09-24 之前被扫过（例如万星的 `elysia395/dsh-wallpaper-engine`），静态审计卡也看不出它的本机路由无鉴权。
3. **0009 `/p/` 详情页审计卡带来的认知陷阱**：Sync 0009 首次在 `/p/` 详情页渲染了 `__P_AUDIT_SECTION__` 能力审计卡（[`scripts/build-site.mjs:1426-1474`](../../scripts/build-site.mjs)），且在 `:1442` 刻意从红线列表中滤除了 `reads credentials/secrets AND has network access` 这条高频泛化告警（只保留能力 chips）。对普通用户而言，这制造了一个危险反差：**12,662 条（77.3%）详情页的“审计卡片”写着「未扫描」，而真正高危的 1,158 条无鉴权 HTTP 路由风险只能靠肉眼读简介末尾那句风险披露**。

---

## 3. 威胁模型与 DSH `0.2.2 → 0.2.3 → 0.3.0-rc.4` 宿主路由准入演进

### 3.1 为什么“只监听 `127.0.0.1`”拦不住浏览器跨站调用

DSH 本地 Web 服务（`dsh-host-webserver`）监听在回环地址（通常 `127.0.0.1`）。当插件通过 `ctx.webServer.register(...)` 注册自定义路由却未核验宿主连接准入时，**用户在浏览器里打开的任意第三方网页**都可以利用简单请求（GET/表单 POST）、无预检请求或 DNS rebinding 直接击中本机回环端点——如果该端点读会话/配置就会信息泄露，如果该端点触发文件写入、shell 执行或配置修改就会造成本地副作用（[`site/guides-content.mjs:818-819,866-867`](../../site/guides-content.mjs)）。

### 3.2 `0.2.2` 的隐蔽版本陷阱：`WebRoute.auth` 被静默忽略

很多插件作者在路由对象里加上 `auth: "required"` 后以为万事大吉，但 `site/guides-content.mjs:820,868` 明确点破了这个致命陷阱：

- **DSH `0.2.2` 运行时会直接忽略 `WebRoute.auth` 字段**；
- 只有 **DSH `0.2.3+` / `0.3.0`** 才真正强制执行路由对象上的 `auth` 声明；
- 因此，只要插件的 `package.json` 里 `engines.dsh` 仍允许 `<0.2.3`（或未声明），装在 `0.2.2` 宿主上的用户依然处于**零鉴权暴露状态**，目录审核仍会强制保留风险披露。

### 3.3 四种合规路由准入方案与“手写检查不豁免”红线

严格对照官方迁移指南（`site/guides-content.mjs:822-836,870-884`）与审核实务，合规与不合规边界如下：

| 实现方式 | 保护 DSH ≤0.2.2？ | 保护 DSH 0.2.3 / 0.3.0？ | 需目录风险披露？ | 适用场景与工程要点 |
|---|---|---|---|---|
| `connection.requestRejection(req)` | **是**（缺失时必须 fail-closed 403） | **是** | **否** | 同时兼容 0.2.2 与 0.2.3+/0.3.0 的首选写法（`!conn \|\| typeof conn.requestRejection !== 'function'` 一律回 403，禁止放行） |
| `connection.admit(req)` | **是**（缺失时必须 fail-closed 403） | **是** | **否** | 鉴权同时需要读取当前已准入连接 `PeerScope` 的路由 |
| `ctx.connection.fetch.register(...)` | **是** | **是** | **否** | 仅给插件自身前端 UI 调用的内部 RPC 接口（不暴露裸 HTTP 路径） |
| `auth: "required"` + `engines.dsh: ">=0.2.3"` | 不适用（已由引擎范围阻断 0.2.2 安装） | **是** | **否** | 仅面向 DSH `0.2.3+` / `0.3.0+` 的新插件 |
| **仅手写 `Host`/`Origin`/标记头或自建 token** | 部分可绕过 | 未接入宿主鉴权 | **是（不豁免）** | **不足以移除披露**——例如 `CoraxEldridge/dsh-message-cite`（仅查标记头）、`psyduck25/dsh-session-manager`（手验 socket+Host+`Sec-Fetch-Site`）均仍保留“没有 DSH 的访问检查”披露 |

### 3.4 DSH `0.3.0-rc.4` 的宿主原生分层：`dsh-host-webserver` + `dsh-client-connection`

经本地 `@deepseek-ai/dsh@0.3.0-rc.4` 源码审计（`.work/dsh-030-audit-report.txt` 与 [`_leverage/leverage/lever-draw-limit/01-trust-layers.md`](../../_leverage/leverage/lever-draw-limit/01-trust-layers.md) §3.5）：

- **`dsh-host-webserver`** 继承 Cordis `Service`，统一接管具名路由（`register` / `registerUpgrade`）、Fetch 风格 `resource(request, peer?)` 与 `registerFallback` 的路由匹配与**路由准入（route admission）**，为所有路由声明 `auth?: 'anonymous' | 'required' | 'deny'`，**缺省即 `'required'`**。
- **职责严格解耦**（`dsh-host-webserver/README.md:93,140`）：`WebServer` 载体**只负责强制执行路由声明，自身不校验任何凭据**（*"the carrier enforces route declarations but verifies no credentials itself"*）；真正完成源策略与 Peer 裁定的是授权监听器 `webserver/authorize` 背后的 **`dsh-client-connection`**（进程级随机启动令牌 + 绑定 authority 的签名 cookie）。
- **直接后果**：在 `0.3.0` 上，开发者“忘了写鉴权”不再导致静默裸奔，而是默认受宿主拒绝；只有主动写 `auth: 'anonymous'`（如 `04-adapt-fork` 为兼容旧模式显式降级）才会打开缺口——**失效方向终于从历史上的 fail-open 翻转为了原生 fail-closed**。

---

## 4. 目录治理闭环与四象限拼图：为什么单靠 CI 拦不住

1. **治理完全落在 CI 门禁之外**：正如 [`_digested/mechanics/submission-gates/00-map.md`](../../_digested/mechanics/submission-gates/00-map.md) 核验，全部 6 条门禁 workflow（`pr-check` / `pr-gate` / `pr-guard` / `regate` / `held-rescan` / `decay-scan`）与 `check-submission.mjs` 连续四轮零判据变动。由于 fork-safe 铁律规定 `pr-check` 不得执行 PR 代码、不联网、不跑扫描器，**HTTP 路由准入核查目前 100% 依赖维护者事后人工审读真实安装源并在 YAML 里手加/手删披露句**。
2. **真实安装源优先法则（`npm > tarball > GitHub`）**：`site/guides-content.mjs:852,900` 反复强调一条极易踩空的审核规则——**如果插件已发布到 npm，只把修复代码推到 GitHub `main` 并提 PR 删除披露会被拒；必须先把修复版本发布到 npm `latest`（或更新 Release tarball）**，因为目录审核一律核查用户实际安装到的可执行产物。叠加 `contributing.md:108-114` 新增的 24h pnpm 冷却期与 npmmirror 缓存延迟，一次完整的“修复 → 发版 → 复核 → 移除披露”存在天然的时间滞后。
3. **拼出完整四象限风险图（衔接 `lever-draw-limit` 三层监管链）**：结合 [`_leverage/leverage/lever-draw-limit/README.md`](../../_leverage/leverage/lever-draw-limit/README.md)、[`01-trust-layers.md`](../../_leverage/leverage/lever-draw-limit/01-trust-layers.md) 与 [`05-network-gate.md`](../../_leverage/leverage/lever-draw-limit/05-network-gate.md)，DSH 插件风险面由四个彼此不可替代的象限拼成：

| 象限 | 回答的问题 | 当前数据源 / 强制点 | 0009 现状与盲区 |
|---|---|---|---|
| **① 安装面静态披露** | 插件代码*可能碰什么*（凭据/文件/shell/外网） | `data/capabilities.json` → `/p/` 审计卡 | **冻结于 `2026-09-24`，仅覆盖 22.7%**；77.3% 显示“未扫描”，不测 HTTP 路由 |
| **② 目录人工入站披露** | 本地 HTTP 路由*是否允许任意网页跨站调用* | `data/plugins/*.yml` 维护者事后标注 | **1,179 条（7.19%）**；不在 CI 门禁内，老存量或未审新条目可能漏报 |
| **③ 宿主运行时入站准入** | 本地 HTTP/WS 请求*由谁放行* | DSH `0.2.3+ / 0.3.0` `dsh-host-webserver` 默认 `auth: 'required'` + `dsh-client-connection` | 0.2.3+/0.3.0 已翻转为 fail-closed；但 **≤0.2.2 宿主仍忽略 `WebRoute.auth`** |
| **④ 运行时出站与读围栏** | 插件/Agent 运行后*真正碰不到什么* | `dsh-sandbox-policy`（仅拦文件写）+ 第三方出口代理/读围栏（见 `lever-draw-limit`） | `workspace-write` **只拦写不拦读**，网络与进程无官方沙箱策略词汇 |

---

## 5. 可执行清单与遗留不确定性

### 给评估者 / 使用者的三步核查

1. **绝不把 `/p/` 审计卡的“未扫描”当成“安全”**：77.3% 的条目和 **98.22%** 的已披露无鉴权 HTTP 路由插件都在 `capabilities.json` 覆盖之外。
2. **装前先扫两处文本**：检查 YAML 描述末尾是否含 `"no DSH access check"` / `"without DSH route admission"`（或中文对应句），高星插件（如万星主题/桌宠）同样不能豁免；同时核对宿主是否已升级至 DSH `0.2.3+` / `0.3.0`。
3. **跨层评估风险叠加**：若一个插件同时满足「暴露无鉴权本地 HTTP 路由 + 带 `fs-write` / `shell` / `credentials` 能力 + 跑在 DSH `≤0.2.2`」，其风险远高于纯只读面板，应强制隔离在独立 profile 中试用。

### 给插件作者的四步迁移清单（移除目录风险披露）

1. 对每一条注册的 HTTP 路由（含通过别名变量调用的 `server.register`）接入上表四种合规模式之一（跨版本兼容首选 `connection.requestRejection(req)` 且缺失时 fail-closed 返回 403）。
2. 若依赖声明式 `auth: "required"` 而不手动调用 `requestRejection`，务必将 `package.json` 中的 `engines.dsh`（或 `dsh.engines.dsh`）收窄至 `>=0.2.3`（或 `>=0.3.0-rc.1`）。
3. **先将修复版本发到真实安装源**（npm `latest` 或新版 Release tarball），再用 `dsh plugin add <pkg>@<ver>` 实测验证（避开 24h 冷却期）。
4. 提交 PR 删除 `data/plugins/<owner>__<repo>.yml` 末尾的披露句，等待维护者复核真实安装产物后合入。

### 遗留不确定性

- **1,179 是已披露下界，而非全库真实暴露总数**：人工审核主要集中在 11–12 月的新增与近期复核批次（93.6% 落在这两个月）；8–10 月入库的 4,000+ 老条目中有多少注册了未鉴权 `webServer.register()` 却尚未被回溯标注，无法从目录文本推算。
- **已修复但未摘帽的滞后量未知**：部分作者可能已在 GitHub `main` 或新版 npm 中补上 `requestRejection`，但尚未提交 PR 删除 YAML 披露句；需直接拉取 1,179 条的 `npm > tarball > GitHub` 产物做静态 AST 复查才能得到净存量。
- **`capabilities.json` 是否恢复增量扫描未知**：仓库 `package.json` 已在 0004 把 `dsh-trust-check` 升级到 `^0.2.1`，但 `data/capabilities.json` 至今仍停留在 `0.1.13 @ 2026-09-24`——静态能力扫描是否会在后续同步重新接入 `build-site.yml` 并扩展到检测 `webServer.register` 路由准入，是下一阶段最值得观察的治理变量。
