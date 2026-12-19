# search-web — 联网检索与正文抓取

> 不触碰用户日常浏览器登录态,通过接管 DSH `ctx.web` 搜索/抓取服务、暴露专用检索工具或提供独立 MCP,把公网搜索引擎、垂直数据源与反爬网页正文可靠地送进对话上下文。

## 定义

1. **核心价值在「找信息与抽正文」而非「操控页面状态」**:输入查询词或公开 URL,输出结构化来源、摘要、论文/垂直数据或清洗后的正文文本;
2. **默认隔离于用户个人浏览器 Profile**:即使内部以本地无头浏览器兜底渲染 JS 页面,也使用临时隔离目录(不读取用户的日常登录 Cookie 与书签);
3. **与相邻分类的划界**:需要驱动用户日常已登录 Chrome/Edge/Firefox 点击填表的归 [automation-bridge](../automation-bridge/README.md);仅连单一闭源商业 SaaS 执行发布/变现的归 [view_tools/integration-bridge](../../view_tools/integration-bridge/README.md)。

## 成员

| 条目 | 实时星标(2026-12-19) | 说明 |
|---|---|---|
| `DDDMUC/dsh-free-search` | **2,258★** (95f) | 全库 `browser` 类第一原生仓(`v1.3.5`,MIT,npm `dsh-free-search`):36 内置 + 11 可选扩展引擎、按 Key 持久化冷却回退、T0–T4 抓取链(含 IPv6 过渡前缀 SSRF 防护与无头 `--dump-dom` 兜底)、12 原生工具/`toolbox` 单工具折叠 + 14 工具独立 stdio MCP([01-dsh-free-search](01-dsh-free-search.md) ★★★) |

**未立卡成员(待孵,2026-12-19 实测)**:

- `liustack/modsearch`(**1,116★*** / 48f,2026-02-22 建仓,⚠ 边车 2026-08-19 153★ / 月下载 8,781):纯文本 agent 联网搜索桥(网页与 X 结构化 JSON 证据);
- `regrevia/Envoy#dsh-envoy`(**277★*** / 24f):链接、视频、PDF 与 Office 文件带原文与时间码读取;
- `anweat/dsh-web-search-pro`(**96★** / 11f):多引擎 Web 搜索增强;
- `A3Boy/dsh-web-tools`(**51★** / 12f):Web 检索与页面读取工具集;
- `drscrewdriver/dsh-union-search`(**34★** / 2f):明确自述脱胎于 `dsh-free-search`,68 引擎并联动 `dsh-browser-cdp` 复用已登录浏览器直搜百度/谷歌等 9 引擎;
- `2672243194/dsh-read-url`(**25★** / 0f):轻量网页正文读取。

## 立卡条件

满足以下任一条件即可立 ★★★ 源码卡:实测 ≥500★、npm 月下载 ≥5,000、或被第三方衍生明确复用其调度/冷却/抽取架构。本轮首立全库 `browser` 类原生第一仓 `DDDMUC/dsh-free-search`(2,258★,且已被 `drscrewdriver/dsh-union-search` 等下游衍生);下轮优先补齐 `liustack/modsearch`(1,116★*)源码卡以完成本子分类双锚对照。
