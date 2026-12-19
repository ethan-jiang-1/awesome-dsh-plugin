# view_browser — 浏览器操控与联网检索

> 状态:**已立(跨域专题),3 张源码级单卡(全部 ★★★)**。数据截止 `main@edb224dca`(Sync 0009,2026-12-19,**16,390** 条 / **15,788** 唯一仓);实时星标与 forks 为 **2026-12-19** 全量实测快照(`stars-2026-12-19.json` / `live-2026-12-19.json` / `radar-9dd2d8e54-to-edb224dca-2026-12-19.json`,见 [`_data/health.md`](../_data/health.md))。其中带 `★*` 为 `pre-dsh-host`(2026-08-13 前建仓的跨宿主项目或早期测试仓),不带 `*` 为 `dsh-native`(原生新仓)。

## 读者与价值

- **谁该读**:想让 DSH 替自己操作已登录的真实浏览器(填表、查后台、抓调试证据、截屏)的开发者与运营团队;需要给无付费搜索 API 的 DSH 补齐免 Key 联网检索与正文抓取的日常用户;以及正在设计浏览器桥接协议、扩展审批围栏或 `ctx.web` 检索路由的插件作者。
- **解决什么**:官方 `browser` 类目只有 **297 条**(占比 1.8%),容易让人低估这条赛道;实际上**浏览器自动化**标签横跨 `ui`/`tools`/`browser`/`session`/`workflow` 共命中 **1,864 条**(全库第 4 大标签),**Web 检索**另占 **239 条**。同一赛道里混杂了「Skill + 本地守护进程」「原生工具 + 侧栏扩展桥」「受管 CDP/Playwright 浏览器」和「纯 HTTP 检索抓取」四套完全不同的安全模型与部署代价。本册用源码级证据把**头部三条真实路线、各自碰不碰你的登录态与 Cookie、以及哪些文档自述已落后于代码**一次拆清。
- **适用面**:需要保留个人/工作浏览器登录态完成跨站点任务的桌面用户(Chrome/Edge/Firefox)、需要零付费额度跑通中文/英文联网研究与论文检索的 DSH 用户;不适合要求所有网页执行必须隔离在云端 MicroVM 沙箱或严禁安装浏览器扩展的强合规环境。
- **业务价值**:直接拿走经过源码核验的三类可落地蓝图——`BrowserSkill` 的 Windows Job Object 前台守护监管 + `DSH_SESSION_ID` 隐式会话隔离、`dsh-browser` 的三层权限工具面 + `nonce` 不可信内容围栏 + 敏感字段脱敏、`dsh-free-search` 的 36+11 引擎按 Key 冷却回退链 + IPv6 过渡前缀 SSRF 防护与 `toolbox` Schema 折叠;同时避开注册表描述滞后、同名 npm 包误装、本机零 Token 扩展 Origin 放行与无头 `--no-sandbox` 等真边界。
- **读法**:每张卡先看前三节(问题 / 适用面 / 业务价值)与一屏架构图,再按需细读「怎么接进 DSH / 关键实现 / 代价与边界」。

![view_browser 插件图谱](plugin-map.svg)

## 为什么单独一册(跨域专题)

按官方类目口径,`browser` 类在 Sync 0009 仅有 **297 条**(上期 281 → 本期 297,新增 20 / 删除 4,278 位独立 owner,单件占比 **94%**),尚未到 400 条的类目大册默认线。但按读者问题与特征标签看,它已是全生态最活跃的跨域能力面之一:

- **`浏览器自动化` 标签**(`census.py` 34 组正则口径):全库命中 **1,864 条**(11.4%,全库第 4),Sync 0006–0008 连续三期增量第一(+450 → +357 → +434),Sync 0009 再增 **+188**(1,676 → 1,864)。其中仅 **181 条**落在官方 `browser` 类,其余散落于 `ui`(386)、`tools`(275)、`session`(100)、`workflow`(98)、`model`(92)、`usage`(89)等类目;
- **`Web 检索` 标签**:全库命中 **239 条**(1.5%),主要分布在 `browser`(81)、`tools`(76)、`ui`(21)、`model`(19);
- **头部星标密度高且分化清晰**:官方 `browser` 类已有 **4 个千星仓**(`Tencent/BrowserSkill` 11,156★*、`DDDMUC/dsh-free-search` 2,258★、`omdsh-dev/dsh-browser` 1,250★*、`liustack/modsearch` 1,116★*),且 `DDDMUC/dsh-free-search` 是全库 DSH 原生仓 Top 20(第 20 位)。

> 口径提醒:标签计数来自注册表描述文本的正则命中,代表「声称涉及浏览器或网页检索的供给面」,不等同于代码级采纳率。

## 边界定义

本册收口回答一个核心问题:**DSH 如何安全、可靠地触达 Web 世界(既有登录态网页的读写操作,以及无登录态的公网检索与正文抽取)?**

| 容易混的 | 归属册 | 划界标准 |
|---|---|---|
| 纯 SaaS/API 集成桥(只调第三方云 MCP/REST) | [view_tools](../view_tools/README.md) | 不操作浏览器页面、不提供通用公网搜索/抓取 |
| 桌面/移动端 24/7 个人数字代理人(含多端 IM + 个人记忆 + 浏览器只是其一行动面) | [view_personal_agent](../view_personal_agent/README.md) | 以「人」和跨端常驻为中心,浏览器非唯一职责 |
| 外部入站工单编排与 Mandate 准入 | [view_proactive_agent](../view_proactive_agent/README.md) | 问「谁触发任务与如何派活」,不问如何读/操作网页 |
| 纯 DSH Web UI 壳/侧边栏/TUI 美化 | [view_ui](../view_ui/README.md) | 改的是 DSH 自己的前端界面,不是操控外部浏览器标签页 |

## 子分类与成员

本册当前落地 **2 个活跃子分类**(`automation-bridge/`、`search-web/`),另有 1 个待孵分支(`browser-runtime/`,暂不建空目录,按 `AGENTS.md` 纪律留在下方待孵池):

| 子分类 | 定位 | 已立卡 | 证据级 |
|---|---|---:|---|
| [automation-bridge](automation-bridge/README.md) | 经浏览器扩展、本地守护进程或 WebSocket 桥操控用户已有真实浏览器(保留登录态/Cookie) | 2 | ★★★ × 2 |
| [search-web](search-web/README.md) | 接管 `ctx.web` 或提供多引擎联网检索、正文抽取、深度研究与防 SSRF 抓取(不碰用户日常登录态) | 1 | ★★★ × 1 |

### 三张卡(全部 ★★★)

| 卡 | 子分类 | 接入形态 | 一句话 | 实时声量(2026-12-19) |
|---|---|---|---|---:|
| [automation-bridge/01-browserskill](automation-bridge/01-browserskill.md) | `automation-bridge` | Skill + 本地 Rust CLI/Daemon + MV3 扩展 | 轻量插件只注 `browser-skill`、修 `PATH` 与管 Windows 前台守护;真实操控走 `bsk` CLI + `DSH_SESSION_ID` 隐式会话隔离 + 独立 Agent Window | **11,156★*** (839f) / npm 公开(待首探) |
| [automation-bridge/02-dsh-browser](automation-bridge/02-dsh-browser.md) | `automation-bridge` | 27 原生 `ctx.tools` + Loopback Beacon/WS + 侧栏扩展 | 把网页转成带编号文本快照 + 17 基础工具 + 1 截图 + 9 动态 CDP DevTools;侧栏对话 + `nonce` 围栏 + 敏感字段脱敏,严格钉版 DSH `0.3.0-rc.1` | **1,250★*** (102f) / 未发 npm(`private`) / 扩散候选 51 |
| [search-web/01-dsh-free-search](search-web/01-dsh-free-search.md) | `search-web` | `ctx.web` 双 Provider 接管 + 12 工具/`toolbox` + 独立 MCP | 全库 `browser` 类第一原生仓:36 内置 + 11 可选扩展引擎、按 Key 冷却回退、T0–T4 抓取链(含 IPv6 过渡前缀 SSRF 卫士与无头兜底)、支持 `0.2.1-rc.2`~`0.3.0-rc.2` | **2,258★** (95f) / ⚠ 边车 2026-08-19 月下载 2,141 |

### 未立卡高优先级候选池(2026-12-19 实测星标)

按技术路线分为三组(均尚未读源码,仅作观察排队):

- **`search-web` 待立卡**:
  - `liustack/modsearch`(**1,116★*** / 48f,2026-02-22 建仓,2026-11-25 push,⚠ 边车 2026-08-19 153★ / 月下载 8,781):纯文本 agent 联网搜索桥(网页 + X 结构化 JSON 证据),`dsh-free-search` 的 `cooldown.js` 源码明确提及借鉴并改进其冷却教训;
  - `regrevia/Envoy#dsh-envoy`(**277★*** / 24f,2026-06-08 建仓):链接/视频/PDF/Office 带时间码溯源阅读器;
  - `anweat/dsh-web-search-pro`(**96★** / 11f)、`A3Boy/dsh-web-tools`(**51★** / 12f)、`drscrewdriver/dsh-union-search`(**34★** / 2f,明确自述脱胎于 `dsh-free-search`,68 引擎并联动 `dsh-browser-cdp`)。
- **`automation-bridge` 待立卡**:
  - `Tabbit-Browser/dsh-tabbit`(**139★** / 14f):Tabbit 浏览器官方 CLI + skill 桥;
  - `angelky7/dsh-browser-control`(**86★** / 13f):本地 WebSocket 操控真实 Chrome;
  - `regrevia/Oxrail#oxrail-dsh`(**74★** / 0f,2026-12-19 radar 月下载 **3,093**):40 个 MCP stdio 工具借已登录 Chrome 开单个 Oxrail 标签组,运行时随包免构建;
  - `GoldenLoaf24h/browserpaw#browserpaw-dsh`(**45★** / 5f,0009 扩散描述候选):本地优先 Chrome/Edge CLI + Skill 桥。
- **`browser-runtime` 待孵分支(受管 CDP / Electron / Playwright 独立运行时,暂不建目录)**:
  - `Fisfzy/dsh-ego-browser`(**646★*** / 72f,2026-08-07 建仓):35 个结构化工具 + 右侧栏实时镜像 + 自带受管 CDP 运行时与 Cookie 导入扩展;
  - `wqty123/dsh-browser`(**231★** / 21f,2026-08-14 建仓):原生 Electron 窗口共享真实浏览器 + 20 个 CDP `browser_*` 工具(名字与 `omdsh-dev/dsh-browser` 撞名,技术路线不同);
  - `drscrewdriver/dsh-browser-cdp`(**86★** / 11f,2026-09-22 建仓):常驻 1 个 `bcdp_status` 工具、其余 33 工具按活动批次解锁(-91.9% schema token 税自述),驱动 Chrome/Edge/Brave/Tabbit/Lightpanda;
  - `anweat/dsh-browser`(**35★** / 13f):自包含 Playwright Chromium + OpenCLI 运行时。

## 稳定性与架构分化判读

精读 3 张 ★★★ 源码卡后,收敛出四条可复核判断:

1. **浏览器操控已清晰裂成「Skill + 外部 CLI 守护」与「DSH 原生工具 + 扩展直连」两派**:`BrowserSkill` 在 `v0.7.1` 彻底放弃自定义 `ctx.tools` 与 Web UI 浮层,转成只占 1,616 行的薄壳插件(注册 `ctx.skills` + 管 Windows 前台守护),把 9.6 万行 Rust 守护与 24.9 万行扩展复用给 Claude Code/Codex/Cursor/DSH 全部宿主;相反,`omdsh-dev/dsh-browser` 深度绑定 DSH `0.3.0-rc.1` 内部契约(`typertGateway.wireStream`、`connection.createPeer`、`dsh-attachment`、`agent.inbox`),换来更低的工具交互延迟与细粒度侧栏审批,代价是每次 DSH 大 rc 升级都可能断裂。
2. **注册表描述普遍滞后于源码演进**:3 张卡里有 2 张出现显著文档漂移——`BrowserSkill` 注册表仍写着旧版「原生浏览器工具 + Web UI 实时观察浮层」,实测代码已重构为纯 Skill + CLI 形态;`dsh-free-search` 注册表仍写「42 个引擎」,实测 `v1.3.5` 已变为 36 内置 + 11 可选独立扩展包(47 个引擎)+ 1 个深度研究扩展。读浏览器类插件绝不能按注册表自述下结论。
3. **「候选 ≠ 采纳」在 `browser` 赛道极其突出**:`delta.py` ③b 统计 `dsh-browser` 有 **51 个**扩散候选(48 同名 + 3 描述),逐条核查可见其中仅少数为直接沿用 `packages/browser/bridge-browser` 子路径的分叉(`graydovee/dsh-browser`、`natgurlain/dsh-browser-agent`、`DightEndless/dsh-browser` 等),其余绝大多数是「给 DSH 写浏览器插件就叫 `dsh-browser-*`」的通用命名碰撞。
4. **安全重心因「是否接触用户登录态」一分为二**:操控真实浏览器的桥(`BrowserSkill`、`dsh-browser`)核心风险是 `<all_urls>` + `debugger`(CDP)扩展权限、本机 WebSocket 鉴权强度与页面提示词注入(`dsh-browser` 用 UUID `nonce` 围栏 + 表单敏感词掩码 + DevTools 独立审批);而联网检索与抓取(`dsh-free-search`)核心风险是公网 URL 诱导内网探测(SSRF,需封死 IPv6 过渡前缀)与自定义 HTTP 路由鉴权(`connection.admit` fail-closed)及无头渲染 `--no-sandbox` 权衡。

## 数据与复现

```sh
python3 _digested/ecosystem/census.py                                              # 16,390 条,browser=297,浏览器自动化=1,864
python3 _digested/ecosystem/delta.py 9dd2d8e54 edb224dca                           # 0009 增量与 dsh-browser 51 候选
python3 _digested/ecosystem/view_data.py                                           # 刷新 cards.json / summary.json / health.md
node _digested/verify.mjs                                                          # 校验全册链接、frontmatter 与图谱一致性
```

实时星标、forks 与 `Oxrail` 月下载均来自 2026-12-19 快照(`stars-2026-12-19.json`、`live-2026-12-19.json`、`radar-9dd2d8e54-to-edb224dca-2026-12-19.json`);注册表基线 `main@edb224dca`。卡内 `repo@commit` 为读源码时的精确 HEAD。
