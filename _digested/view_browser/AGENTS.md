# `view_browser/` 工作规则

浏览器操控与联网检索跨域专题册。0009 首立,覆盖官方 `browser` 类(297 条)与跨类「浏览器自动化」(1,864 条)、「Web 检索」(239 条)的核心代表;现有 2 个子分类(`automation-bridge/`、`search-web/`),3 张源码级单卡(全部 ★★★),另有 `browser-runtime/` 待孵(尚无卡,不建空目录)。

> 写作顺序:新卡先写 `它替谁解决什么问题 / 适用面 / 业务价值`,再进八段并配手绘架构 `.svg`;规范见 [`../_view/WRITING.md`](../_view/WRITING.md)。
>
> 通用纪律(数字可复现、时效标注、单卡不跨卡对比、五步生长闭环)只在 [`../AGENTS.md`](../AGENTS.md);本文件只写本册特有的判断线索。

## 四条技术路线(读源码先分型)

浏览器相关插件名字高度趋同(`dsh-browser-*`、`*-search`),动笔前先看真实 `package.json`、`cordis.patch.yml`、`src/` 或 `lib/`,把对象准确归入四类之一:

| 路线 | 落位 | 源码判据 | 重点读什么 |
|---|---|---|---|
| **Skill + 本地 CLI/Daemon + 扩展桥** | `automation-bridge/` | 只注 `ctx.skills`(无或极少 `ctx.tools`),实际靠模型调 Shell 执行外部 CLI,再连本地 daemon + 扩展 | Skill 注入作用域防遮蔽、`PATH` 补救、Windows Job Object 守护进程管理、IPC/WS 鉴权、会话隔离变量(如 `DSH_SESSION_ID`) |
| **原生 `ctx.tools` + WS/MCP + 扩展桥** | `automation-bridge/` | 直接向 `ctx.tools` 注册 `browser_*` 工具,通过本机 WS/Beacon 或 MCP stdio 驱动用户已安装的浏览器扩展 | WS 握手与 `Origin`/Token 边界、动态工具组(如 CDP DevTools 仅 Chrome 注册)、审批策略、宿主 rc 钉版范围 |
| **受管 CDP / Electron / Playwright 运行时** | `browser-runtime/`(待孵) | 插件自起或接管独立 Chromium/Electron/Playwright/Tabbit 进程,可选从日常浏览器导入 Cookie | 独立 profile 隔离度、人机接管机制、常驻工具的 Schema Token 税、无头/有头进程树清理 |
| **纯联网检索与抓取 Provider** | `search-web/` | 注册 `ctx.web.registerSearchProvider` / `registerFetchProvider` 或独立检索 MCP,不操控用户日常登录标签页 | 引擎目录与按 Key 冷却回退、运行时接管 vs 静态 patch 冲突、`web_fetch` SSRF 防护与无头兜底参数 |

## 本册特有的判断线索

- **核实「注册表描述 vs 真实源码」漂移。** 浏览器生态迭代极快,`BrowserSkill` 在 `v0.7.1` 已从原生工具 + Web UI 浮层重构为纯 Skill + CLI 监管,`dsh-free-search` 引擎数已从自述的 42 演进为 36 内置 + 11 可选扩展包。任何「工具数、引擎数、是否有 UI 浮层、是否发 npm」必须直接读 `package.json` 与 `src/`/`lib/` 核验,绝不照抄 `data/plugins/*.yml`。
- **拆开「是否接触用户已登录浏览器态」的安全模型。**
  - 接管用户日常 Chrome/Edge/Firefox 的插件,必查四处:① 扩展 manifest 权限(`<all_urls>`、`debugger`、`webRequestBlocking`、`nativeMessaging`,静态 `content_scripts` 还是按需 `scripting.executeScript`);② 本机 WebSocket/HTTP 鉴权(是否有 loopback 免 Token 捷径、是否校验 `Origin`/`Host` 防 DNS rebinding、非 loopback 是否拦截敏感 RPC);③ 页面防提示词注入与隐私脱敏(是否带随机 `nonce` 不可信内容围栏、是否屏蔽 `password`/信用卡表单、`screenshot` 与 CDP `eval`/抓包是否强制人工审批);④ 会话/标签页隔离(后台 Agent Window vs 直接操作用户当前标签页)。
  - 纯检索/抓取插件,必查四处:① `web_fetch` 是否拦截私有地址、回环、云元数据与 IPv6 过渡前缀(NAT64 `64:ff9b::/96`、6to4、Teredo)及重定向每一跳 DNS 重查;② 自定义 `/api/*` HTTP 路由是否复用宿主 `connection.admit` fail-closed 鉴权与同源检查;③ 兜底拉起本地无头浏览器时是否传了 `--no-sandbox`、是否用临时 `--user-data-dir` 隔离日常 Cookie、退出时能否清理整个多进程树;④ 凭据走宿主 `credentials` 服务还是明文落盘,日志是否脱敏。
- **严防 `dsh-browser` 扩散候选与同名 npm 包误判。**
  - `delta.py` ③b 对 `dsh-browser` 的 51 个候选大多是通用命名碰撞(`wqty123/dsh-browser`、`anweat/dsh-browser` 等走完全不同架构),只有共享 `packages/browser/bridge-browser` 子路径或明确引用上游协议的才算衍生/分叉。
  - `omdsh-dev/dsh-browser` 本身 `private: true` 未发 npm,npm 上的无作用域 `dsh-browser` 属无关项目;单卡 frontmatter 必须以真实 `package.json` 核定 `npm:` 字段(`npm: none` 表示未发单一包)。
- **区分宿主背书(`★*`)与原生声量(`★`)。** `Tencent/BrowserSkill`(2026-06-22 建仓,11,156★*)是服务多宿主(Claude Code/Codex/Cursor/OpenClaw/DSH)的独立大项目;`omdsh-dev/dsh-browser`(2026-08-06 建仓,1,250★*)因早于 2026-08-13 分界带 `★*`,但其代码系专供 DSH 构建;`DDDMUC/dsh-free-search`(2026-08-14 建仓,2,258★)才是 `browser` 类原生第一仓。星标、npm 下载、扩散候选三量纲分开写并标日期。
- **跨册边界清楚,不重复收卡。** 纯云端 API/MCP 桥归 `view_tools`;包含浏览器但以 24/7 个人数字代理人为中心的归 `view_personal_agent`;只改 DSH 自身壳面的归 `view_ui`。跨册只留链接。

## 刷新与完成判据

- 每轮同步后:看 `browser` 类、`浏览器自动化`/`Web 检索` 标签增量,以及 `dsh-browser`/`dsh-free-search` 的扩散变化;重点跟踪待孵 `browser-runtime/` 候选(`Fisfzy/dsh-ego-browser`、`wqty123/dsh-browser`、`drscrewdriver/dsh-browser-cdp`)与 `search-web/` 高星候选(`liustack/modsearch`、`regrevia/Oxrail`)是否达到立卡或新开子分类条件。
- 新增或更新单卡后同步 `plugin-map.svg`、`view_data.py`,并在有新可复用架构模式或反模式时沉淀进 [`../_view/04-leverage.md`](../_view/04-leverage.md);本册入口登记在 [`../_view/README.md`](../_view/README.md) 与 [`../00-index.md`](../00-index.md)。
- 完成判据:通过 `node _digested/verify.mjs` 与 `python3 -m unittest discover -s _digested/ecosystem -p 'test_*.py'`,所有卡 frontmatter、`npm:` 字段与最新快照一致,每张 ★★★ 卡均附带手绘架构 `.svg`。
