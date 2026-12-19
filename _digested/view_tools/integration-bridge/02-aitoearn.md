---
kind: card
domain: tools
subcategory: integration-bridge
repo: yikart/AiToEarn
commit: 5c327587468445ce7dfb9364212a5402a166f50d
evidence: 3
status: active
asof: 2026-12-19
---

# aitoearn — 内容变现桥:OAuth 2.1 全套自实现的远程 MCP 桥 + 13 子技能包

> 证据等级:★★★(源码级;`yikart/AiToEarn@5c327587468445ce7dfb9364212a5402a166f50d`,2026-12-04,插件位于 `skills/dsh-plugin-aitoearn/`)。
> 数据截止 `edb224dca`(2026-12-19;初立卡基线 `9dd2d8e54`,2026-12-04)。⚠ 星标 **30,447★** 为 **2026-12-19 live 快照实测**(2026-12-05 初查时为 29,096★ / 4,985 forks),且属**主项目**(DSH 插件只是仓内一个子目录);插件未发 npm,无下载量纲。

![AiToEarn 一图总览](02-aitoearn.svg)

## 它替谁解决什么问题

自媒体运营者与一人公司(OPC)主理人,每天要把同一条内容发到抖音、小红书、快手、B站、公众号,海外还要 TikTok/YouTube/Instagram/X——每个平台一个创作者后台、一套格式、一次登录、一遍手动上传,发布完还要各自盯数据。笨办法是开八个浏览器标签逐个传,或买一个 SaaS 分发工具把账号凭据交给又一个中间商。

这个插件把整条链路接进 DSH 会话:模型先用 13 个子技能生成文案/图片/视频(含火山引擎 MediaKit 的 Seedance 视频生成、Seed Audio 配音、CloudEdit 云端剪辑、ASR 转写),再经 `channel-publish` 一步发布到**已绑定**的渠道账号,由 AiToEarn 云负责各平台的格式适配与上传。创作者在对话里说"把这条视频发到抖音和小红书",不再开浏览器。

## 适用面:谁该用、谁别用

**适合**:已有 AiToEarn 账号并绑定渠道账号的个人创作者与 OPC;能接受内容与发布指令经 AiToEarn 云(aitoearn.cn 国内站 / aitoearn.ai 国际站)中转;Node ≥ 20;装了 dsh-market 或会用 git 直装。

**不适合**:不愿把渠道账号关系托付给第三方云服务的团队——发布动作全部走云,本插件只是 OAuth + MCP 的桥;要求内容不出本机的合规场景;想本地白嫖各平台官方 API 的人——这里没有平台官方 API,只有 AiToEarn 的聚合服务。

**前置条件**:`dsh-market` 搜索 `aitoearn` 安装(或 git 直装子目录);**必须手动登录一次**:`~/.dsh/profiles/<profile>/node_modules/.bin/aitoearn login [--site cn|ai]` 完成 OAuth 授权;国内站/国际站授权**不通用**,选错站只会得到空工具列表。

## 业务价值

**能算清的**:1 次 OAuth 登录换来远程 MCP 的全部工具(README 自述 13 个子技能对应的生成/转写/发布能力),免掉逐能力申请平台 API 的流程;发布动作从"每平台一次手动上传"(N 个后台各一次)变成"会话内一句话 + 云端分发";工具列表随授权状态自动增删,重授权后无需重装插件(`lib/index.js:157-166` 的 mtime 轮询)。

**只是预期**(推断,无实测数字):发布时效提升、内容质量由 Seedance/Seed Audio 模型带来的提升、跨平台数据回收的运营价值——本卡没有发布成功率与增长数据。

## 一屏事实

| 项 | 值 |
|----|-----|
| 条目 | `yikart/AiToEarn#dsh-plugin-aitoearn`([registry](../../../data/plugins/yikart__AiToEarn--skills-dsh-plugin-aitoearn.yml)),tools 类 |
| 迁移 | 0008 轮从 `packages/dsh-plugin-aitoearn` **改名迁移**到 `skills/dsh-plugin-aitoearn`(76% 相似度);0007 前已入册(PR #18128「omnichannel content operations plugin」) |
| 自述 | 「自媒体运营增长变现专家:生成文案/图文/短视频,一键分发抖音、快手、小红书、公众号、bilibili、Facebook、TikTok 等」 |
| 星标 | **30,447★**(2026-12-19 live 快照实测;2026-12-05 初查 29,096★ / 4,985 forks;主项目创建于 2025-02-24,TypeScript,377 MB) |
| 包形态 | `dsh.bundle.patch`(`package.json` 的 `dsh.bundle.patch` 指向 2 行 `cordis.patch.yml`);**不发 npm**,走 dsh-market / git 直装;`engines.node >= 20`;插件版本 0.1.1 |
| 代码规模 | 插件 JS 共 **1,433 行**(oauth 672 + mcp 193 + index 184 + tool-bridge 113 + cli 153);技能内容 856 KB(13 个子技能 SKILL.md + references + evals JSON) |
| 远程依赖 | AiToEarn 云 MCP:`https://aitoearn.cn|ai/api/ai/agent/mcp`,Streamable HTTP;工具面由服务端动态返回 |
| 仓库 commit | `5c327587`(2026-12-04,`fix(skills): 补齐各平台 MCP 手动配置与空结果提示`) |

## 它到底是什么

**它不是"又一个 MCP 客户端插件",而是一个双提供方插件:一半是技能包,一半是带 OAuth 的远程工具桥。**`lib/index.js:1-8` 的头注释自己写明两个职责:① 把打包的 `skills/` 目录注册为 skill provider;② 自持一条 OAuth 鉴权的 MCP 连接,把远端工具注册到 `ctx.tools`。

两个提供方的分量完全不同:

- **技能侧是纯内容**:`skills/aitoearn/SKILL.md`(118 行)是一张路由表,按任务把模型引到 13 个子技能文档(视频生成 Seedance 2.0/2.5、音频 Seed Audio、CloudEdit 云剪辑 basic/planner、ASR、媒体理解、图片创作/编辑、channel-publish、browser-operations 等)。每个子技能带 references,部分带 evals JSON——这是 856 KB 的提示词工程,不是 856 KB 的代码。
- **工具侧是远程的**:所有"生成/剪辑/发布"工具由 AiToEarn 云的 MCP server 动态提供,本地 `lib/` 只负责鉴权、传输与注册。本地代码里没有任何一个业务工具的实现。

所以这个插件的本地形态小(1,433 行)而信任面大:工具列表、工具行为、内容处理全部由云决定。

## 怎么接进 DSH

- **bundle patch,两行**(`cordis.patch.yml`):`insert` 一条 `id: dsh-plugin-aitoearn`,`config` 只有 `serverName: aitoearn` 与 `site: cn`。没有 `dependencies`、没有 `prepare`,因为不发 npm、不做构建(`package.json` 明确 `files` 里带 `registry/`——它把自己要进 awesome-dsh-plugin 的收录条目也打包随仓库分发)。
- **注入声明**(`lib/index.js:181`):`inject = ['skills', 'tools']`,`apply()` 里 `ctx.skills.registerProvider(() => provider)`(`lib/index.js:177`)后按配置起 MCP 连接。
- **技能提供方**(`lib/index.js:35-64`):扫 `skills/` 下每个含 `SKILL.md` 的子目录,自己写了一个覆盖「单行值 + `>-`/`|` 折叠块」的 frontmatter 解析器,候选统一 `rank: 600`、`modelInvocable + userInvocable`。
- **登录走 CLI**:`scripts/aitoearn.mjs`(153 行)提供 `login / status / refresh / logout`;登录后令牌落在 `~/.aitoearn/oauth.json`,插件每 15 秒看一次它的 mtime。
- **权限边界**:插件不申请 DSH 的文件/网络沙箱豁免声明——它所有网络都指向所选站的 MCP 端点;工具在远端执行,本地只做注册与结果投影。

## 关键实现

**OAuth 2.1 全套自实现**(`lib/oauth.js`,672 行,本插件最重的一段):

- 发现 → 动态客户端注册(RFC 7591)→ 授权码 + PKCE(S256)→ 设备码兜底(仅在服务器元数据声明 `device_authorization_endpoint` 时才把该 grant 加入请求,`oauth.js:256-260`);无 DCR 时回退 `AITOEARN_OAUTH_CLIENT_ID` 环境变量并给出人话报错(`oauth.js:243-252`)。
- 令牌存储:`~/.aitoearn/oauth.json`,**按 server origin 分键**,写入后 `chmod 0600`(best-effort,失败静默,`oauth.js:66`);读取方用 mtime 判断令牌文件是否被外部改动(`storeMtimeMs`,`oauth.js:100`)。
- 双站隔离:`SITES` 表(cn/ai)+ `DEFAULT_MCP_PATH`,配置可被 `AITOEARN_MCP_URL` / `AITOEARN_SITE` 覆盖(`lib/index.js:93-99`);两站令牌存同一文件但按 origin 分键,授权本身不通用。

**自维护 Streamable HTTP MCP 客户端**(`lib/mcp.js`,193 行):不用 `@deepseek-ai/dsh-mcp-client`,因为「OAuth 令牌会过期刷新,无法经 cordis config 注入」(`mcp.js:4` 注释)——它逐请求注入 `Authorization` 头,遇 401/403 先强制刷新令牌重试一次,仍失败才抛 `McpAuthError`(`mcp.js:116-122`)。

**热重同步**(`lib/index.js:148-172`):`ctx.effect` 里启动时 `sync('startup')`,然后 `setInterval` 每 15 秒(`RESYNC_INTERVAL_MS`,`index.js:19`)检查 `oauth.json` 的 mtime——CLI 重新登录后**无需重启宿主**,客户端 close 后重新握手,授权后的工具列表替换匿名列表。注销/清理路径统一走 disposers Map。

**工具命名镜像官方**(`lib/tool-bridge.js:1-13`):第一行注释「Mirror @deepseek-ai/dsh-mcp-client's tool naming」——`mcp__<server>__<raw>` 超过 64 字符或含非法字符时,截断 + `sha256(server\0name)` 前 12 位做后缀,保证与官方桥的命名可预测一致;结果投影按 text/image/audio/resource 分型,media 内容丢弃只留占位说明。

## 为什么它突出

- **声量**:**30,447★**(2026-12-19 live 快照实测;2026-12-05 初查 29,096★ / 4,985 forks),主项目带 Trendshift 徽章——在全库中属于极少数达到 3 万星量级的**社区项目**(非机构官方宿主背书仓)。
- **形态信号**:0008 轮把收录路径从 `packages/` 迁到 `skills/` 并随包自带 `registry/data/plugins/` 条目副本——上游项目把 DSH 当**一等分发目标**维护,而不是顺手挂个链接。
- **机制独特性**:自身集成了「OAuth 2.1 全套自实现(DCR + PKCE + 设备码兜底)+ 自维护 Streamable HTTP MCP 客户端(突破静态 cordis config 注入限制,支持 401/403 自动刷新重试)+ 15 秒 mtime 热重同步 + 13 子技能包」的双提供方结构;各集成桥路线的横向比较见 [integration-bridge/README.md](README.md)。
- **扩散**:0(0009 delta ③b 无 aitoearn 同名/描述候选)。

## 代价与边界

- **云中转是结构性代价**:内容、发布指令、渠道账号关系全部经 AiToEarn 云;插件本地没有任何脱云的降级路径——云不可用 = 13 个业务工具全灭,只剩技能文档可读。
- **令牌文件明文落盘**:`oauth.json` 是明文 JSON,0600 是 best-effort(`chmod` 失败被 `catch` 吞掉);与 DSH 沙箱无关,任何能读 `$HOME` 的进程都能拿到。
- **双站陷阱**:cn/ai 授权不通用,`site` 配错时插件只打一条 warn 日志然后给你空工具列表(`index.js:144-146`),没有硬失败。
- **工具面不可控**:远端 MCP 返回什么工具,本地就注册什么;服务端改工具集/语义,本插件无从钉版——`serverName`/`site` 是仅有的两个本地旋钮。
- **15 秒轮询**:mtime 轮询是常驻开销(极小,但存在于每个装了它的 profile)。
- **技能体积**:856 KB 提示词内容随包分发,13 个子技能的路由质量决定实际体验——本卡未逐个评测子技能。

## 可信度与复现

**读了**:插件全部五段 JS(`lib/index.js` 184 行、`lib/oauth.js` 672 行、`lib/mcp.js` 193 行、`lib/tool-bridge.js` 113 行、`scripts/aitoearn.mjs` 153 行)、`cordis.patch.yml`、`cordis.patch.yml.tpl`、`package.json`、`README.md`、`skills/aitoearn/SKILL.md` 全文与 references 目录结构。**没读**:AiToEarn 云端 API 与桌面应用本体(377 MB 主仓的业务代码)、13 个子技能的 references 全文。

```bash
git clone --depth 1 https://github.com/yikart/AiToEarn.git && cd AiToEarn
git rev-parse HEAD                 # 5c327587468445ce7dfb9364212a5402a166f50d
wc -l skills/dsh-plugin-aitoearn/lib/*.js skills/dsh-plugin-aitoearn/scripts/*.mjs
cat skills/dsh-plugin-aitoearn/cordis.patch.yml
gh api repos/yikart/AiToEarn --jq .stargazers_count   # 2026-12-19 实测 30447(12-05 初查 29096)
```

## 待验证

- 发布动作的审计与撤销:channel-publish 发布后能否在会话内查询/撤回任务,失败重试语义是什么(README 未写,技能文档未深读)。
- OAuth scope 粒度:令牌是否区分"读渠道数据"与"代发布",能否只授只读。
- 自实现客户端 vs 官方 `dsh-mcp-client` 的行为差异清单(除令牌注入外,重试/超时/Tool 结果投影是否完全对齐)。
- 13 个子技能 evals JSON 的实际通过率(`skills/aitoearn/evals/*.json` 只看了文件名)。
- Web profile(`dsh web`)下 `~/.dsh/profiles/web/node_modules/.bin/aitoearn` 路径解析是否与 README 一致。
