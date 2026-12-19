# `view_model/` 工作规则

model 类目大册。`829` 条（占全量 `16,390` 的 `5.1%`，排第 7）、Sync 0009 新增 `96`（删除 `9` / 改类 `0`）、owners `714`（单件 `91%`），全仓「模型聚合/路由」标签 `946` 条（`+95`）。当前 **3 张单卡全部 ★★★**。数据截止 `edb224dca`（2026-12-19）。

> 写作顺序：单卡先写 `它替谁解决什么问题 / 适用面 / 业务价值`，再进八段；规范见 [`../_view/WRITING.md`](../_view/WRITING.md)。
>
> 通用纪律（底线、八段模板、默认门槛、七步同步）只在 [`../AGENTS.md`](../AGENTS.md)；本文件只写**本册特有的判断线索**，不重复通则。

## 分型（会随生态重划）

`free-providers`（免费/订阅聚合）/ `provider-connect`（模型平台直连）/ `routing-gateway`（路由与网关）。

## 本册特有的判断线索

- **官方 API vs 账号订阅 vs 逆向客户端/免密伪装必须拆开看**：`model` 类的头号风险不是“功能多不多”，而是**接入协议的合规与封禁边界**。读源码时必须核清：① 请求发往谁（官方公开 API、平台桌面端私有接口、第三方免密公共网关还是维护者自建云中转）；② 鉴权靠什么（自有 API Key、官方 OAuth、从本机桌面 App 解密提取凭据、或伪造客户端指纹/调用原生风控 SDK）。**“能正常扣费/返回 200”绝不等于获得官方授权**。
- **警惕“Star-for-Inference”星标放大，不把星标等同于企业级采用**：`model` 类既有“冻结边车漏采（2026-08-19 边车最高仅 62★，漏掉全部千星/十万星后发新仓）”的盲区，也出现了**把免费推理门槛与 GitHub 给仓点 Star 绑定**的新型声量机制（如 `Ebony-Vinyl/dsh-our-free-model` 录得 99,881★ 仅 2,900 forks，星叉比 34.4:1）。判断真实影响力时，必须同时看源码里的鉴权激励机制、第三方伴生插件耦合面与 npm 下载。
- **区分 DSH 接缝层：Provider 注册 vs 控制面路由 vs 本地代理网关**：
  1. **Provider 层**（调 `ctx.llm.registerAdapter`）：直接把新模型/通道塞进 DSH 模型选择器，通常附带本地回环 shim 或上游协议转换；
  2. **路由/编排控制面**（读 `ctx.llm.listProviders` / `listModels`，经 `ctx.tools` / `ctx.commands` / `typert` 做任务拆分、预算预占与 CLI 派发）：不伪造模型来源，价值在多模型/多 CLI 调度与费用治理；
  3. **本地转发网关**（起 `127.0.0.1` HTTP 端口对外暴露 OpenAI/Anthropic 协议）：必须核查回环绑定、密钥校验、DNS-rebinding 围栏（Host/Origin）与局域网中继白名单。
- **凭据与正文落点是必查红线**：所有卡必须逐项核实——提示词与附件是否经过第三方中转服务器、令牌/refresh token 是否明文落盘或写进 `$DSH_HOME`、是否执行本机第三方二进制（如 `ELECTRON_RUN_AS_NODE`、`turing_sdk.node`、Bun worker 或非沙箱 PTY）。
- **同名不等于衍生**：注册表里存在多条名为 `dsh-model-router` 与 `dsh-workbuddy-*` 的独立实现；统计扩散时必须逐条核对是否共享配置/HTTP 路由/依赖（如调用 `dsh-connect-workbuddy` 签到路由或读写 OFM `combos`），不得把同名竞品混算为采纳。

## 刷新

数字随 `census.py` / `delta.py` 与全量星标快照更新；衍生先用关键词扫描 `data/plugins/*.yml` 再人工核实耦合层。本册首批 3 张锚卡已全为 ★★★ 源码级；后续优先评估 `XDTrees/dsh-workbuddy-xdpool`、`V1ki/dsh-plugin-subscriptions`、`WSL043/dsh-codex-subscription`、`Mars-Sea/dsh-commandcode-provider`、`lili-luo/dsh-plugin-bundle` 与透明故障切换派路由插件。
