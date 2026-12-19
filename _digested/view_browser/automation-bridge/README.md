# automation-bridge — 浏览器自动化桥接

> 把用户日常已登录的 Chrome / Edge / Firefox 经由本地扩展与守护进程或 WebSocket 桥接进 DSH,让 Agent 读页面、点控件、填表、调试或截屏。

## 定义

1. **驱动用户已有真实浏览器**:复用意图明确指向用户本机的 Chrome/Edge/Firefox 及其既有登录态、会话与 Cookie,而非另起无状态 HTTP 客户端;
2. **以「本地桥 + 浏览器扩展」为通信主干**:DSH 侧通过 Skill+本地守护进程(CLI/IPC/WS)或原生 `ctx.tools`+本地 WebSocket/MCP 与扩展双向通信;
3. **与相邻分类的划界**:不依赖用户浏览器登录态的公网搜索/正文抓取归 [search-web](../search-web/README.md);自带受管 Electron/Chromium/Playwright 运行时、默认不以日常浏览器扩展为唯一执行面的归待孵分支 `browser-runtime`(见 [view_browser/README.md](../README.md))。

## 成员

| 条目 | 实时星标(2026-12-19) | 说明 |
|---|---|---|
| `Tencent/BrowserSkill#dsh-plugin-browserskill` | **11,156★*** (839f) | 跨宿主大仓的薄 DSH 插件(`v0.7.1`,MIT,npm `@wxg-prc-cpg/browser-skill-dsh-plugin`):只注册 `browser-skill`、修 `PATH` 与管 Windows 前台守护;操控走 9.6 万行 Rust `bsk` CLI/daemon + 24.9 万行 MV3 扩展 + 独立 Agent Window([01-browserskill](01-browserskill.md) ★★★) |
| `omdsh-dev/dsh-browser#packages/browser/bridge-browser` | **1,250★*** (102f) / 扩散候选 51 | DSH 专供双向桥(`v0.0.7`,MIT,`private: true` 未发 npm):27 个原生 `ctx.tools`(17 文本 + 1 截图 + 9 动态 CDP DevTools)+ 侧栏对话 + Loopback Beacon + `nonce` 围栏与细粒度审批,严格钉版 DSH `0.3.0-rc.1`([02-dsh-browser](02-dsh-browser.md) ★★★) |

**未立卡成员(待孵,2026-12-19 实测)**:

- `Tabbit-Browser/dsh-tabbit`(**139★** / 14f):Tabbit 浏览器官方 `tabbit-cli` + skill 桥接与沙箱诊断;
- `angelky7/dsh-browser-control`(**86★** / 13f):通过本地 WebSocket 操控真实 Chrome(默认关闭需在设置中手动开启);
- `regrevia/Oxrail#oxrail-dsh`(**74★** / 0f,2026-12-19 radar 月下载 **3,093**):40 个 MCP stdio 工具借已登录 Chrome 开单个可见 Oxrail 标签组,运行时随包免构建;
- `GoldenLoaf24h/browserpaw#browserpaw-dsh`(**45★** / 5f):本地优先 Chrome/Edge CLI + Skill 桥(一键暂停、站点权限控制)。

## 两条路线的横向对照(读哪张卡)

| 维度 | [01-browserskill](01-browserskill.md) | [02-dsh-browser](02-dsh-browser.md) |
|---|---|---|
| **DSH 接入层** | `ctx.skills` 技能包 + `PATH` 补救 + Windows 前台守护(无 `ctx.tools`,依赖 DSH Shell 调 `bsk`,无 Shell 场景退回 `bsk mcp`) | 27 个原生 `ctx.tools` + `webServer` 升级路由 + `typertGateway`/`connection` 双向 RPC + 浏览器侧栏对话 UI |
| **宿主耦合度** | 极低(仅 peer `@deepseek-ai/cordis` + `schemastery`,不碰 DSH 内部网关/会话服务) | 极高(精确钉版 `dsh 0.3.0-rc.1` 15 个内部 peer 包 + Node `^24.22.3 \|\| >=26.13.1`) |
| **标签页隔离与交互** | 独立后台 **Agent Window** + `DSH_SESSION_ID` 自动分会话;借用户标签页需 `bsk tab borrow` 显式授权 | 直接跟随并操作用户当前/选定标签页 + 侧栏内逐操作/按 Origin 审批;DevTools 组独立审批且不走 Origin 白名单 |
| **本机鉴权边界** | 守护进程校验扩展 Origin + 本地 HMAC / 远端 TLS Bearer 配对(兼容 `TrustLocal`/未配对 Legacy) | Loopback `chrome-extension://*` 走零配置免 Token 捷径;Firefox `moz-extension://*` 与非本机强制 256-bit Bearer Token + 禁 10 个敏感网关 RPC |
| **分发方式** | 公开 npm(`@wxg-prc-cpg/browser-skill-dsh-plugin`) + 商店版 Chrome/Edge 扩展 + 按需下 `bsk` 二进制 | `private: true` 不发 npm,通过 `install.sh`/`install.ps1` 构建并加载未打包本地扩展(`~/.dsh/browser-extension`) |

> 关于 `omdsh-dev/dsh-browser` 在 Sync 0009 `delta.py` ③b 的 **51 个扩散候选**(48 同名 + 3 描述):逐条核验仅极少数为沿用 `packages/browser/bridge-browser` 子路径的直接分叉(`graydovee/dsh-browser` 6★、`natgurlain/dsh-browser-agent` 2★、`DightEndless/dsh-browser` 1★)及跨平台重写(`jaibhasin/dsh-browser-agent` 12★、`youbaiyun/dsh-browser-crossplatform#bridge` 7★),其余多为通用命名碰撞(如 `wqty123/dsh-browser` 231★ 属 Electron CDP 独立浏览器)。

## 立卡条件

满足以下任一条件即可进入 ★★★ 源码立卡:实测 ≥500★、npm 月下载 ≥3,000 且机制非纯壳包装、或被 ≥5 个第三方条目实质复用同一桥接协议。本轮首批立卡的 `BrowserSkill`(11,156★*)与 `dsh-browser`(1,250★*)均过千星且代表本子分类两条截然不同的架构范式;下一批优先考察 `regrevia/Oxrail#oxrail-dsh`(月下载 3,093)与 `Tabbit-Browser/dsh-tabbit`(139★)。
