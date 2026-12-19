# enhance-shell — 增强现有壳

> 在 DSH 现有界面上加东西:侧栏、Tab、批注、续跑、流式渲染、观测驾驶舱、导航条。不替换宿主界面。

## 定义

插件挂进已有 UI 的扩展点(slot / Tab 注册 / 输入触发 / 装饰 / 投影观测面),用户的界面骨架不变。判定标准:卸载后原界面仍可用,只是少了一块。

## 成员(人工确认的头部例子,非全量归类;7 张 ★★★ 源码卡)

| 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 说明 |
|------|---:|---:|------|
| bowenliang123/dsh-context | 5,659★ / — | 416★ / — | 上下文/成本/Fleet 编队 7 面观测驾驶舱:三投影 + 双 `DetailShadow` + 15 条鉴权 POST 路由 + 可审计兼容矩阵;0009 扩散 **70 候选**(多为词根撞名,含显式引用;注册表 `usage` 类跨类归入,[07-dsh-context](07-dsh-context.md) ★★★) |
| omdsh-dev/DSH-better-sidebar | 5,526★ / 331,403/mo | 2,216★ / 39,717 | 侧栏工作台;0009 `delta.py` ③b **74 个第三方候选**(1 同名 fork + 73 描述,抽样 3 家中 1 硬依赖),平台候选([01-better-sidebar](01-better-sidebar.md) ★★★) |
| FSMargoo/dsh-at-file | 580★ / 15,341/mo | 394★ / — | ⛔ `deprecated`:输入框 `@` 引用只传路径;已被官方 0.2.1 内置 `@file` 取代,在 0.2.1-rc.5 疑似 Host 半加载失败([02-at-file](02-at-file.md) ★★★) |
| ZSeven-W/dsh-openpencil | 273★ / 3,415/mo | 119★ / 2,562 | 设计预览/编辑;插件零渲染代码,强绑外部 Rust OpenPencil + 原生二进制;读路径不查 sandbox([03-openpencil](03-openpencil.md) ★★★) |
| omdsh-dev/dsh-annotation | 175★ / 13,509/mo | 76★ / — | 选区批注;批注=纯文本提示词,气泡里“看不见”是发完从 DOM 剪掉,零结构化字段([04-dsh-annotation](04-dsh-annotation.md) ★★★) |
| HsiangNianian/dsh-auto-continue | 225★ / 15,082/mo | 26★ / 3,804 | 重启/失败自动续跑 + 宿主侧单引擎;9 类收尾判据、9 道闸门、冷读预算;0 扩散但同名 5 家([05-auto-continue](05-auto-continue.md) ★★★) |
| Laplace-bit/dsh-smooth-stream | 109★ / 2,945/mo | 33★ / 937 | 流式字符揭示 + 合成层跟随弹簧;运行时改 slot component 接管,0 扩散但近义 4 家([06-smooth-stream](06-smooth-stream.md) ★★★) |
| whiteguo233/dsh-openbiliclaw | 79★ / — | 45★ / — | 右侧抽屉面板(未立卡) |
| vlln/dsh-navbar | — | 41★ / — | 会话节点导航条(未立卡) |
| alingalingling/ui-status-label | — | 38★ / — | 状态标签自定义(未立卡) |

## 立卡条件

≥500 星,或被 ≥5 个第三方条目点名(扩散信号)。

> 历史破例:`at-file`(初立 394★ ⚠ / 3 扩散)、`openpencil`(119★ ⚠ / 0 扩散)、`annotation`(76★ ⚠ / 7 同名实现)、`auto-continue`(26★ ⚠ / 高下载)、`smooth-stream`(33★ ⚠ / 手感样本)均按机制样本破例立卡;`dsh-context`(2026-12-19 实测 5,659★ / 70 扩散候选,注册表 `usage` 类第 1)已远超双门槛并跨类纳入本子分类。现 7 张卡全部为 ★★★ 源码卡且齐备 `WRITING.md` 读者优先三节;默认门槛未变。

## 生长

这是 `ui` 里**最容易长出平台与高频工作台**的分支(`better-sidebar` 0009 扩散候选升至 74 条,`dsh-context` 以 5,659★ 成为观测驾驶舱标杆):插件越多地往同一扩展点注册,那个扩展点就越接近标准。新卡优先看“被多少人接入”、机制工程密度与真实月下载,而不是单看星标。

**但“被接入”与“同名扩散”要分层拆清**。`at-file` 的 3 家扩散里只有 1 家(`dsh-at-any`)硬分叉它的 `inputTriggers` 源;另外 2 家分别转向官方 `ctx.fileReferences` 与工具注册——生态收敛到的是**宿主的**引用接口,不是这个插件的 `atFile` 端点。它自己的 README 也已承认被官方 `@file` 取代,Host 半依赖的 `ctx.settings.register` 在 0.2.1-rc.5 已不存在。**这是本册第一个“被宿主内置能力取代”的样本**。`dsh-context` 在 0009 `delta.py` ③b 命中 **70 个第三方候选**(67 同名 + 3 描述),其中 67 个同名项大多是通用 `dsh-context-*` 词根命名碰撞(如 `budget`/`guard`/`diet`),而显式引用它的下游条目(`XS-dev/dsh-tokscale-usage`、`jh0oo/dsh-session-purge` 等)代表真实联动面。

`dsh-context` 展示了**重工程观测型增强壳**的标杆做法:3 个持久化投影 + 双内存 `DetailShadow`(64 + 8 MiB) + V8 堆 `2/3` 冷读闸门 + 15 条全走 `connection.fetch.register` 的鉴权 POST 路由 + 客户端仅硬注入 `['slots','locale']` 的全可选接缝设计,以及 77 KB 可审计的 `docs/compatibility.md` 与 79k 行测试。代价是必须支付“镜子税”(镜像 7 处官方内核公式,含未导出的占用率算法)、对 `tools.register` 做运行时包装,并注意其宿主外联(`models.dev` 列表价、`api.deepseek.com/user/balance` 及 `@main` 赞助推荐卡片)。

`openpencil` 走的是另一条路:插件不含渲染代码,预览靠外部二进制、编辑靠 loopback daemon 的 iframe,自己只留能力令牌与草稿事务。**形态独特不等于可复制**——零第三方提及,私有 `.op` 格式与 20,875 行适配层把后来者挡在门外。

`annotation` 是**接入点稳定、编码各异**的样本:DSH 三层都没有原语(消息级装饰无槽、草稿无“引文块”、回复无字段可挂),所以 7 家同名实现各写一套格式;它们互不引用,0 代码扩散。它的批注不是结构化字段,而是 Enter 时拼进草稿的纯文本块,发完再从用户气泡 DOM 剪掉——**消息正文/会话日志里其实永久留着批注块**。

`auto-continue` 则是**高下载(2026-12-19 达 15,082/mo)、零扩散**的样本:引擎在 host 进程单实例,9 类 `turn/end` 收尾分实时/扫描两路判定,`aborted{user|parent|hook}` 与 `blocked` 永不续跑;重复防护五层(回显 id 消费、单飞定时器、inbox 提优先级、扫描台账、交接 5min)。它没有授权层的 `/api/auto-continue-action` 是这层要盯的安全边界。

`smooth-stream` 是**手感型**样本:两个独立时钟——字符揭示(压力曲线 + 600cps 上限 + 收尾斜坡)与跟随弹簧(半隐式弹簧 + 合成层 transform 表达滞后);接管靠运行时改 `conversation.chat.node` 的 `entry.component`,不打宿主源码补丁。扩散 0,但同名 1 家、近义 4 家、反向需求 1 家(专门关平滑滚动),说明“需求被独立复现,实现不被引用”。

⚠ **权限边界(读源码后确认)**:

- `better-sidebar` 的 `path-security.ts` / `fs-operations.ts` 头注明写 **workspace 包含检查已被移除**,路由可达宿主用户可达的任何路径;`src/` 内无 sandbox 策略链引用,唯一准入是连接层的 `requestRejection`。
- `at-file` 的 Host 半直接 `node:fs` 遍历/`stat`,**不走 DSH 的 sandbox/policy 链**;符号链接 `realpath` 后会被跟随,词法包含检查会把 `@ext/passwd` 判成“工作区内”。
- `openpencil` 的读路径同样用裸 `node:fs`、不查 `sandboxPolicy`;编辑器保存绕过 DSH fs 抽象,只有两个写工具强制 sandbox 模式。
- `dsh-context` 的 15 条 HTTP 路由**全部走 `connection.fetch.register` 继承宿主鉴权**(无未授权接口),且不直接裸写工作区文件;但需留意两处高权限动作:`src/host/balance.ts:111-130` 会调 `ctx.credentials.resolve()` 读取 DeepSeek API Key 查询官方余额,`src/host/attribution.ts:112-161` 会在运行期包装 Cordis 原始 `tools.register` 实例做来源归因,且启动即预热拉取远端 `@main` 的赞助推荐卡片 `recoms.json`。

选这类“增强壳”时,面板/索引/观测能力往往触及宿主机文件系统、凭据服务或框架实例——**扩展点是公开的,不代表权限边界是插件自己守的**。
