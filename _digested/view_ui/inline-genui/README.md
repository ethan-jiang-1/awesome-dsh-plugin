# inline-genui — 内联生成式 UI

> 由模型在回复流里渲染交互组件:HTML 卡片、图表、表单、Canvas 应用。

## 定义

输出侧扩展:模型生成的不只是文本,而是可交互的 UI 片段。判定标准:组件出现在聊天流内,不是固定位置的侧栏或页面。

## 成员(人工确认)

| 条目 | 实时(2026-12-19) | 边车 ⚠(08-19) | 说明 |
|------|---:|---:|------|
| omdsh-dev/dsh-genui | 1,172★ / 60,443/mo | 224★ / — | 模型写 `dsh-ui` JSON 围栏,浏览器在同源 DOM 替换为 React 树;0009 `delta.py` ③b **30 个第三方候选**(5 同名 + 25 描述,本轮新增同名 `liuxing7954/dsh-plugin-genui`;候选≠采纳,初查人工筛得 10 条非假阳性含 3 个伴生依赖)([01-genui](01-genui.md) ★★★) |
| Nagi-ovo/dsh-visualize | 360★ / — | 180★ / — | 工具调用交整段 HTML,宿主包进 `<iframe sandbox="allow-scripts">` + 帧内 CSP;1,817 行 lint 是质量闸不是安全闸;0 第三方扩散([02-dsh-visualize](02-dsh-visualize.md) ★★★) |
| pengyue-polaron/deepseek-harness-genui | — | 41★ / — | React/TS 任务应用,支持 Canvas 与全屏(未立卡) |

## 立卡条件

≥800 星,或被 ≥5 个条目引用为渲染宿主。

> 历史破例:`dsh-genui`(⚠ 224★,现实时已跨千星达 1,172★ / 60,443 月下载)与 `dsh-visualize`(⚠ 180★ / 实时 360★)按“子分类两条相反安全渲染路线样本”立卡,现均为 ★★★ 源码卡且已补齐 `WRITING.md` 前三节;默认门槛未变。

## 生长

这是**最像“新范式”的分支**:如果模型生成的 UI 成为主流,生成协议与安全边界(渲染任意 HTML 的风险)会成为生态级问题。写卡时必须回答“渲染在哪一层、沙箱边界在哪”。

**源码给出两个相反的答案**:

- **`dsh-genui`:声明式 JSON + 宿主同源 React**。主通道不是工具调用,而是模型在回复正文里写 `dsh-ui` 围栏、由浏览器半替换成 React 树;渲染跑在 **DSH 页面同源 DOM**,没有 iframe/sandbox 隔离。安全模型是“模型只能写声明式 JSON,渲染器是可信代码”:行内富文本自己 tokenize,不走 `innerHTML`;mermaid 用 `securityLevel: 'strict'` 后再正则复检;ECharts option 深度清洗。残余风险不在“任意 HTML”,而在 **60 个组件与四个重引擎自身的 0-day**——一旦渲染层被绕过,就是宿主同源失守,没有 CSP 兜底。
- **`dsh-visualize`:任意 HTML + 不透明来源 iframe**。模型把整段 HTML/CSS/JS 当工具参数交出来,宿主不解释它,只负责包文档、上 CSP、塞进 `sandbox="allow-scripts"`(无 `allow-same-origin`)的 iframe;帧内 CSP `default-src 'none'`、`connect-src blob: data:`,网络/表单/弹窗/顶层导航全禁。代价是宿主对画出来的东西一无所知:没有元素树、没有事件 schema,回传只能是 `postMessage` 字符串,每条隧道自己重做鉴权/限长/限频。它的 1,817 行 lint 是质量闸——**预览发生在校验之前,所以 CSP + 沙箱才是唯一安全边界**。

两条路线的成本刚好互补:前者把成本放在**组件集与 schema 演进**,并凭借声明式协议在生态里长出 30 个扩散候选(含 3 个明确伴生依赖);后者把成本放在**安全隔离、CSP 与流式隧道层**,因不暴露可挂接的组件协议而第三方扩散仍为零。两者的可借鉴之处都不只是 UI 外观,而是“把不可信输出接入宿主时如何选型隔离模型”。
