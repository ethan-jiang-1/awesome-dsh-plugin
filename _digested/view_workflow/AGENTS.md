# `view_workflow/` 工作规则

workflow 领域册。`1,074` 条(占全量 `6.6%`,第四大类)、Sync 0009 新增 `149`(删除 `9` / 改类 `0`,占比 `+0.2pp` 与 `ui` 并列提速最快)、owners `916`(单件 `91%`),当前 **8 张单卡全部 ★★★**。数据截止 `edb224dca`(2026-12-19)。

> 写作顺序:单卡先写 `它替谁解决什么问题 / 适用面 / 业务价值`,再进八段;规范见 [`../_view/WRITING.md`](../_view/WRITING.md)。
>
> 通用纪律(底线、八段模板、默认门槛、七步同步)只在 [`../AGENTS.md`](../AGENTS.md);本文件只写**本册特有的判断线索**,不重复通则。

## 分型(会随生态重划)

`external-engine`(挂外部引擎)/ `multi-agent`(多智能体)/ `governance`(profile 级治理与路由)/ `vertical-preset`(垂直预设)。(主动式 agent 已升级为独立专题 [`../view_proactive_agent/`](../view_proactive_agent/README.md)。)

## 本册特有的判断线索

- **本册是“声量 × 扩散”两轴的校准地**:`ouroboros`(`6,450★` 主仓)与 `AI-Novel-Writer/Pagekin`(`3,416★` 主仓,插件已冻结)星标最高却零第三方提及;原生真锚是 `agent-teams`(`3,388★ / 72,237/月`,6 条真衍生/硬依赖)。
- 判断顺序:
  1. 先看形态:纯配置包 / 挂 MCP / 本地实现 / 垂直重写——门槛决定可模仿性与宿主耦合面;
  2. 再看扩散:零衍生是“依赖外部引擎别人复制不了”,还是“根本没人跟随”;
  3. 再查宿主版本兼容性(`watch` / `frozen` 风险极高,如 `0.1.5.x` 换 `0.2.x` `agentPreset` 与 `toolFilter` 断代);
  4. 最后给结论:真锚 / 明星 / 机制参考。
- `multi-agent` 是**最可能长出标准协议**的分支(任务板 = 共享状态接口),写卡时重点看:状态存在哪、冲突怎么裁决、失败怎么收敛、人保留哪些验收闸。

## 刷新

数字随 `census.py`/`delta.py`;实时星标/下载走 `live_probe.py` + `radar_probe.py`(见 [`../_method/02-anchor-metrics.md`](../_method/02-anchor-metrics.md)),历史边车数字必须标 ⚠。下一轮重点盯 0009 冒头的原生高活跃条目(`dsh-deepseek-flow`、`teamlead`)与新垂类预设(`ai-fiction-writer`、`PaperEcho`)。
