---
title: "沙箱生成界面 · dsh-visualize"
domain: reshape-product
kind: sample
positioning: "`Nagi-ovo/dsh-visualize@0.1.10`：模型把任意 HTML 当工具参数输出，宿主用不透明 iframe + 严苛 CSP 隔离执行，对照 dsh-genui 同源路线。"
takeaway: "流式预览早于 lint 执行，故 `<iframe sandbox=\"allow-scripts\">`（无 allow-same-origin）+ 严苛 CSP 是唯一安全边界；新标签页外壳零脚本；回传通道只写草稿不代发。"
read_when: "要交付不可信 HTML/Canvas/WebGL 生成式界面；或对比同源组件协议与沙箱 iframe 路线。"
status: observed
updated: 2026-12-19
---
# 沙箱生成界面 · dsh-visualize:把不可信 HTML 关进不透明来源的 iframe

> **研究范围**：固定提交 `Nagi-ovo/dsh-visualize@6a713a7`（`@nagi-ovo/dsh-visualize@0.1.10`，2026-11-15），交叉核验自 `_digested/view_ui/inline-genui/02-dsh-visualize.md`；详见[`18 源码复核`](./_证据/18_沙箱生成界面-dsh-visualize-源码复核.md)。源码与 27 份测试声明已读，未跑 vitest 与真浏览器攻击矩阵（无 `[RUN]`）。
> **类**:`2` 内容形态 · **层**:3（槽位：`tool.call.toolview` / `input.dock` / `turnTail`）+ 4（工具与技能协议） · **★ 360**（2026-12-19 实时，pushed `2026-12-11`；npm 月下载快照缺失标注 `—`；**满足 plugin 门槛 ★ ≥ 200**）
> **一句话**：它与 [`21_生成式界面-dsh-genui`](./21_生成式界面-dsh-genui.md) 构成“内容形态”的另一极——模型直接交出可含 `<script>` 的 HTML 片段，宿主不解释组件树，而是用不透明来源 iframe、帧内 CSP、零脚本新标签页外壳与受限 `postMessage` 隧道把它关在宿主同源之外。
> **借鉴价值**：**① 流式预览在 lint 之前执行，所以 `<iframe sandbox="allow-scripts">`（禁 `allow-same-origin`）+ `default-src 'none'` / `connect-src blob: data:` CSP 才是唯一安全边界，lint 只是质量闸门；② 新标签页若用 Blob URL 天然同源，必须套一层零脚本、零模型文本的外壳再嵌转义 `srcdoc` iframe；③ 卡片回传 `dshViz.prompt` 要求焦点 + `userActivation` + 限频 + 只写草稿永不代发，把“开启新回合”的授权留在人手里；④ 诚实面对 CDN 白名单的单向外带通道与高度通道缺 `event.source` 一致性边界。**

> **样本档案**
> **repo**:[`Nagi-ovo/dsh-visualize`](https://github.com/Nagi-ovo/dsh-visualize) · **npm**:`@nagi-ovo/dsh-visualize@0.1.10` · **零 runtime 依赖**（9 个 peer 全为 `@deepseek-ai/*` 与 `react`）
> **目录条目**:`data/plugins/Nagi-ovo__dsh-visualize.yml`（`ui`）
> **装法**:`dsh plugin --profile web add @nagi-ovo/dsh-visualize` → 重启宿主并刷新页面（第四册 `[RUN]` E13）
> **证据链**：固定提交 `6a713a7` 的安全边界、流式同步、1,817 行 lint、SSRF 防护与三通道桥核验见[`18 源码复核`](./_证据/18_沙箱生成界面-dsh-visualize-源码复核.md)。同源组件路线对照见[`21_生成式界面-dsh-genui`](./21_生成式界面-dsh-genui.md)。

---

## 它想干什么 · 为什么值得借鉴

**意图。** 让模型在对话流里直接画出交互式图表、模拟器、Canvas/WebGL 演示甚至整页微应用，而不必等插件作者把每一种视觉表达做成声明式组件 schema。它交付的单位是一张**内容寻址、可增量打补丁的沙箱 HTML 卡片**（`inline` / `wide` 聊天卡，或 `page` 独立标签页启动卡），并把服务端零外部进程、零 API key、零 runtime 依赖守成硬约束。

**意义。** 它补齐了生成式 UI 架构光谱的另一半，直接与 `21_生成式界面-dsh-genui` 形成对照：后者用“60 组件声明式 JSON + 宿主同源 React 树”换取主题一致性与类型校验，但没有 iframe 沙箱、任何重库绕过即同源失守；`dsh-visualize` 反过来把模型输出视为**不可信程序**，把工程重心压在安全隔离与质量闸门上（全仓最厚的两个文件是 1,817 行的 `lint.ts` 与 633 行的 `VisualizeCard.tsx`）。对于任何想把“模型生成的任意前端代码”接进宿主的产品，它演示了每一道不可或缺的隔离层。

**用户价值。** 装之前，想让模型画交互模拟器或自定义可视化只能复制代码去本地开网页，或冒着 XSS 风险直接渲染 HTML；装之后，模型调用单一工具 `visualize`（`create`/`update`），参数流边生成边在输入框上方 150ms 节流预览，落定后成为带主题变量桥接的交互卡片，点卡片按钮只会把草稿写进输入框等待用户确认发送。代价落在表达规范与维护成本上：宿主对帧内元素树一无所知，只能靠 CSS 变量约定复用主题；为了兼容 0.1.1 → 0.2.2-rc.3 六代宿主，代码背着 4 处分叉兼容层，且 `$DSH_HOME/visualize` 下的卡片文件只增不减。

**表达（界面与交互）。** 全部挂在官方公开槽位而非 DOM hack：`tool.call.toolview`（keyed 替换通用工具行）、`conversation.input.dock`（流式预览）、`conversation.chat.turnTail`（回合折叠时补显卡片，toolview 可见时自动去重）与设置页风格编辑器。生成中折叠流式面板即可隐藏；`page` 模式在对话里只放标题 + 摘要 + 缩略图启动卡，真页面在新标签页打开；卡片触发 `dshViz.prompt` 时若输入框已有用户手写草稿绝不覆盖，只写空草稿或自己上次写的草稿。

## 0. 一页速览(想抄的人只看这 20 行)

| 问题 | 它的答案 | 支撑 |
|---|---|---|
| 生成协议是什么 | 单一 `visualize` 工具（`action: create\|update`、`mode: inline\|wide\|page`、`fragment: <HTML 字符串>`），非 Markdown 围栏、非组件 JSON schema | `[SRC-TARGET]` `src/tool.ts:102-153`、`assets/visualize-skill.md:38-42` |
| 一张卡的三种状态 | 参数态（150ms 流式预览）→ 文件态（`$DSH_HOME/visualize/sessions/...html`，`update` 在文件态做唯一匹配补丁）→ meta 态（`tool/result` 持久 meta，重放只读 meta） | `[SRC-TARGET]` `src/fragment.ts:50-76,132-171,349-389`、`src/storage.ts:1-9` |
| 核心安全边界 | **`<iframe sandbox="allow-scripts">`（禁 `allow-same-origin` 等全部高危标志）+ 帧内 `CSP meta`（`default-src 'none'`、`connect-src blob: data:`、7 CDN 白名单）** | `[SRC-TARGET]` `src/window-doc.ts:20`、`src/client/VisualizeCard.tsx:365`、`src/shell.ts:35-48,133` |
| 为什么 lint 不是安全边界 | 流式预览阶段空壳帧就会克隆执行已闭合 `<script>`，而 lint 仅在 `execute` 时跑；**CSP + 沙箱是唯一安全防线，lint 只是质量闸门** | `[SRC-TARGET]` `src/shell.ts:210-271`（`:241,266`）、`src/tool.ts:246` |
| 新标签页怎么避免同源失守 | Blob URL 天然带宿主来源 → 新标签页外壳零 `<script>`、零模型文本，只包一个转义后的全视口 `srcdoc` 沙箱 iframe | `[SRC-TARGET]` `src/window-doc.ts:1-15,63,75-82`；`[TEST]` `window-doc.spec.ts:24-38` |
| 卡片怎么回传宿主 | 三条 `postMessage` 桥：`height`（限高 cap）、`dshViz.state`（16 KB/卡、256 KB 总量，父页定 key 存 `localStorage`）、`dshViz.prompt`（焦点 + `userActivation` + 300ms + 只写草稿永不代发） | `[SRC-TARGET]` `VisualizeCard.tsx:289-372`、`prompt-bridge.ts:26-109`、`card-state.ts:37-112` |
| 循环与坏代码熔断 | 1,817 行线性扫描 `lint.ts`（11 error + 9 warn，读不准降级 warn 防误杀）；同 error code 连续 3 次拒载发 STOP；`selfRepair` 每回合最多 2 次 steer 且跳 subagent | `[SRC-TARGET]` `src/lint.ts:6-12,51-155`、`src/lint-gate.ts:32,88-95`、`src/self-repair.ts:89,402-418` |
| 服务端图片与文件防线 | `/api/dsh-visualize/image` 在 DNS 解析钩子逐地址判公网 + 字面量 IP + 逐跳重定向防 SSRF；卡片库拒 `..`/`~`/符号链接逃逸 | `[SRC-TARGET]` `src/images.ts:502-514,529`、`src/storage.ts:108-146,380` |
| 已知残余风险 | ① 7 个 CDN 允许列表可经 `<img src>` 单向外带卡片自身内容/已存状态（不含宿主凭据）；② 帧发 `postMessage` 用 `'*'`；③ 高度通道漏校验 `event.source`；④ 工作区风格文件（≤4 KB）可构成提示注入面 | `[SRC-TARGET]` `shell.ts:22-40`、`viz-helper.ts:250,264`、`VisualizeCard.tsx:346-357`、`style-guide.ts:28-35` |

---

## 1. 它在产品里的位置（与 `21_生成式界面` 路线对照）

| 维度 | [`21_生成式界面-dsh-genui`](./21_生成式界面-dsh-genui.md) | 本卡 `22_沙箱生成界面-dsh-visualize` |
|---|---|---|
| 模型交付物 | **数据**（60 组件白名单的声明式 JSON 围栏 / `render_ui`） | **程序**（任意 HTML/CSS/JS fragment 工具参数） |
| 挂载位置与隔离 | 宿主同源 DOM 直接 `createRoot`（**无 iframe 沙箱**） | **`<iframe sandbox="allow-scripts">` 不透明来源 + 严苛 CSP** |
| 接缝方式 | DOM MutationObserver 接管 markdown 代码块 + `toolview` / `dock` | 纯公开槽位：`tool.call.toolview`（keyed）+ `input.dock` + `turnTail` |
| 表达力上限 | 受 60 个组件与固定 schema 约束；加表达力须发新版组件 | 浏览器能力减去 CSP/沙箱（Canvas、WebGL、WASM、7 CDN 图表库） |
| 成本落点 | 组件库演进 + 64 KB `SKILL.md` + 4 个重引擎懒加载资产 | 安全隔离（CSP/沙箱/零脚本外壳/SSRF）+ 1,817 行 lint + 隧道鉴权 |
| 动作回环 | 直接 `conversation.send` 排入新用户消息（需另做权限/幂等） | `dshViz.prompt` **只写输入框草稿、永不代发**，必须人按发送 |

> **选型判据**：要强主题一致、结构化可访问性、低安全隔离要求 → 看 `21`；把模型输出当不可信代码、需要自由 Canvas/WebGL 交互与宿主同源零失守 → 抄本卡 `22`。

---

## 2. 机制与安全边界(可照抄的部分)

### 2.1 三道不可缺的浏览器隔离墙

1. **属性最小化**：`<iframe sandbox="allow-scripts">`，严禁叠加 `allow-same-origin`（一旦同时给 `allow-scripts` 与 `allow-same-origin`，帧即可删掉自身 sandbox 属性并直读宿主 DOM/cookie/storage），同时不给 `allow-popups`/`allow-forms`/`allow-modals`/`allow-downloads`/`allow-top-navigation`。
2. **帧文档内嵌 CSP**：`default-src 'none'`；`connect-src blob: data:` 彻底切断 `fetch`/`XHR`/`WebSocket`；`frame-src`/`object-src`/`base-uri`/`form-action` 全 `'none'`；仅对静态资产放行 `blob: data:` 与 7 个版本钉死 CDN。
3. **新标签页零脚本外壳**：任何由宿主页面 `URL.createObjectURL` 产生的 Blob 页都继承宿主同源，因此 `src/window-doc.ts` 构造零 `<script>`、零模型文本的静态 HTML 外壳，仅把转义后的帧文档塞进全视口沙箱 iframe 的 `srcdoc`。

### 2.2 为什么必须把“质量闸门”和“安全边界”拆成两层

流式体验要求模型还没写完参数时就 150ms 节流预览，而预览帧在 `execute` 之前就会插入已闭合 `<script>`。因此作者明确把 `lint.ts`（1,817 行、11 error + 9 warn，含 1 MB 敌意输入 ≤200ms 性能预算）定位为**质量闸门**（挡骨架标签、JSON 转义残渣、未钉版 CDN），读不准时宁可降级为 warn 也不误杀，把安全底线 100% 交给沙箱与 CSP。

### 2.3 父页收口的三条 `postMessage` 隧道

| 通道 | 父页校验 | 后果与上限 |
|---|---|---|
| `height` | `type` + `token`（**缺 `event.source` 校验**，属一致性缺陷） | 只改 frame 高度，上限 inline 800 / wide 1200 / page 800 |
| `dshViz.prompt` | `event.source === frame.contentWindow` + `token` + **帧持焦点** + `navigator.userActivation` + 300ms 节流 + ≤2000 字符 + 仅写空草稿或本卡上次草稿 | **只落草稿、永不代发**；开启新回合只能由人按发送 |
| `dshViz.state` | `event.source` + `token` + 父页按 `session+path` 计算 key | 16 KB/卡、256 KB 总量，配额满退内存态 |

---

## 3. 体验

- **安装与降级**：`dsh plugin --profile web add @nagi-ovo/dsh-visualize` 后重启宿主；在非 web 宿主或客户端半未加载时，工具仍正常返回一行文本确认、卡片静默不渲染，不阻塞启动（硬依赖仅 `tools`/`skills`/`fs`，其余全 feature-detect 可选）。
- **主题无缝但靠约定**：卡片重建帧文档时将宿主 `--dsw-alias-*` 设计变量映射成帧内 `--dsh-viz-*`，再叠加当前风格与用户自定义风格文件（单文件上限 4,096 B）。
- **回合折叠不丢失**：宿主默认折叠过程行时，`turnTail` 槽位补显本轮卡片，并通过 `shown-cards.ts` 避免与可见 `toolview` 重复渲染。

---

## 4. 证据与边界

| 口径 | 值 / 说明 |
|---|---|
| ★ / 扩散（2026-12-19 实时） | **360★**（pushed `2026-12-11`；2026-08-19 边车 180★）；npm 月下载快照未覆盖（`—`）；全库 16,390 条扩散 **0**（无暴露 service key，仿制需重写 9.5k 行安全栈） |
| 固定版本与体量 | `6a713a7`（`@nagi-ovo/dsh-visualize@0.1.10`）；`src/` 32 文件 9,521 行、`tests/` 27 spec / 329 `it`、`lib/client.js` gzip 49 KB、零 runtime 依赖 |
| **已知边界** | ① 7 CDN 白名单可通过 `<img src>` 单向外带卡片自身内容/已保存状态（不含宿主凭据）；② 桌面端新标签页打开在 README 标为已知失效；③ 6 代 DSH 兼容分支重；④ 卡片文件在 `$DSH_HOME/visualize` 不自动清理 |

---

## 5. 可迁移洞察

| 触发问题 | 可迁移洞察 | 机制依据 | 为什么有效 / 代价 | 移植时改什么 | 成立边界 | 抄错后果 |
|---|---|---|---|---|---|---|
| 模型生成的 HTML/JS 需要进对话流且不可信 | 用 `<iframe sandbox="allow-scripts">`（严禁 `allow-same-origin`）叠加帧内 `default-src 'none'` / `connect-src blob: data:` CSP 隔离执行，不把代码塞进宿主 DOM。 | `[SRC-TARGET]` `6a713a7` `window-doc.ts:20`、`VisualizeCard.tsx:365`、`shell.ts:35-48,133`；`[TEST]` `shell.spec.ts:15-19`。 | 帧为不透明来源，彻底隔绝宿主 DOM/cookie/storage 与任意外连；代价是宿主看不到内部元素树，主题与交互全靠桥。 | 按产品是否允许第三方 CDN 决定是否进一步收紧 `img-src`/`script-src` 为纯 `blob: data:`。 | 若放行 CDN 白名单，`<img src>` 仍可构成单向外带通道；未在真 Chrome 做攻击矩阵 `[RUN]`。 | 误加 `allow-same-origin` → 帧内 JS 可拆除自身沙箱并接管宿主会话。 |
| 流式预览要在校验完成前渲染 | 把静态 lint 明确定位为质量闸门而非安全边界，确保预览帧本身已处于完整沙箱 + CSP 下。 | `[SRC-TARGET]` `shell.ts:210-271` 预览期即执行闭合 `<script>`，`tool.ts:246` 落定后才跑 `lint.ts`。 | 首 token 即可流式出图且不放松安全底线；代价是预览阶段需要独立空壳帧和增量 DOM 同步逻辑。 | 绝不在预览帧放松 CSP；对静态扫描器加敌意输入时间预算（如 1 MB ≤200ms）。 | 预览期恶意脚本仍可消耗帧内 CPU 或利用放行的 CDN 打点。 | 把安全全压在 `execute` 阶段的 lint → 攻击者在流式预览阶段就完成执行。 |
| 卡片需要“在新标签页打开全屏页面” | 当新标签页通过宿主创建的 Blob URL 打开时，外壳 HTML 必须零脚本、零模型文本，只包一个全视口转义 `srcdoc` 沙箱 iframe。 | `[SRC-TARGET]` `window-doc.ts:1-15,63,75-82`；`[TEST]` `window-doc.spec.ts:24-38` 断言外壳零 `script`/`img`。 | 避免 Blob URL 继承宿主同源导致 XSS；代价是新页多一层嵌套 iframe 且依赖 `window.open` + `createObjectURL`。 | 给外壳加自动化测试锁死“0 script / 0 模型文本”，并检查 Electron 等桌面壳的新窗行为。 | 桌面壳中 `window.open` 可能失效（README 已知问题）；外壳若被后人塞入脚本即破防。 | 直接把模型 HTML 塞进宿主创建的 Blob URL → 完整同源 XSS。 |
| 沙箱内卡片需要触发下一轮对话 | 回传通道必须校验 `event.source`、帧焦点、`userActivation` 与频率，且**只把文案写入输入框草稿、永不代发**、不覆盖用户已有草稿。 | `[SRC-TARGET]` `VisualizeCard.tsx:312-329`、`prompt-bridge.ts:26-32,62-109`。 | 恶意或失控卡片无法自激烧 token 或诱导模型执行工具；代价是用户多点一次发送。 | 所有 `postMessage` 通道（含高度等辅助通道）统一校验 `event.source === frame.contentWindow`。 | 帧侧 `postMessage('*')` 仍可能被同页其他脚本监听；本样本高度通道漏校 `event.source`。 | 卡片点击直接 `conversation.send` → 隐藏脚本或误触可循环驱动模型执行越权操作。 |
| 卡片生成失败容易陷入模型死循环 | 对质量错误设同 code 连续 3 次 STOP 熔断，对补丁模式把旧卡既有问题降级 warn，回合尾 steer 设硬次数上限并跳过 subagent。 | `[SRC-TARGET]` `lint-gate.ts:32,88-95,127-162`、`self-repair.ts:89,402-418`。 | 防止坏格式消耗整轮上下文，也不逼模型在局部修改时重修全部旧账；代价是达到阈值后该轮无卡片产出。 | 按自家工具错误码定义熔断次数、旧账豁免规则与 subagent 跳过开关。 | 补丁 `old_str` 不唯一反复失败仍会消耗模型步数。 | 无熔断无限重试 → 单次画图把上下文与费用烧干。 |
| 插件需要替模型抓取图片并回给前端 | 服务端代理取图必须在 DNS 解析钩子逐地址校验公网 IP、字面量 IP 先判、逐跳重定向复检，且对本地路径拒 `..`/`~`/符号链接。 | `[SRC-TARGET]` `images.ts:502-514,529`、`storage.ts:108-146,380`；`[TEST]` `images.spec.ts`、`storage.spec.ts`。 | 挡住 DNS Rebinding、302 跳转内网/云 metadata 与路径穿越；代价是自建图片代理路由与自定义 lookup。 | 凡接收模型 URL 或路径的服务端路由都复用同一套 SSRF + realpath 守卫。 | 仅防服务端取图 SSRF，不替代浏览器侧的 CSP 控制；未在真实网络环境实测。 | 仅做 URL 字符串黑名单 → 302 重定向或 DNS Rebinding 直接打穿内网与云元数据接口。 |

## 6. 失效条件与降级

| 触发 | 行为 |
|---|---|
| 非 Web 宿主 / 客户端半未加载 | 工具仍返回一行文本确认，卡片不显示，宿主正常启动 |
| 生成中途中断 | 不落盘卡片，流式预览随调用卸载 |
| 静态 lint 报 error（连续 3 次同 code） | 拒写文件与渲染；第 3 次追加 STOP 指令勒令停手并向用户说明 |
| 补丁 `old_str` 不唯一或不匹配 | 拒改文件并回引真实片段文本 |
| 服务端图片抓取失败 / 命中内网地址 | 渲染占位框 + 返回原因，逐图失败不拖垮整张卡 |
| `localStorage` 配额满或隐私模式 | 卡片状态退回内存态，刷新即失 |
| 桌面壳打开新标签页 | README 记录已知失效（`window.open` / Blob 行为限制） |

## 7. 开放问题

- [ ] `[OPEN]` 需要在真 Chromium 中跑一次恶意 fragment 矩阵，实测 `fetch`、`window.open`、`top.location`、CDN `<img src>` 外带与 `worker-src blob:` 的真实拦截表现。
- [ ] `[OPEN]` 桌面壳下“在新窗口打开”无反应的底层原因，以及是否可通过独立桌面协议窗口替代 Blob URL。
- [ ] `[OPEN]` 工作区 `.dsh/visualize-style.md` 拼入技能正文带来的持久化提示注入风险，是否应加“工作区风格需用户显式信任”开关。
- [ ] `[OPEN]` 在 `@deepseek-ai/dsh@0.3.0-rc.4` 上实测 `tool.call.toolview` / `input.dock` / `turnTail` 六代兼容分支是否需要更新。
