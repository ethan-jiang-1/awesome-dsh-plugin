# `view_memory/` 工作规则

memory 领域册。`667` 条(占比 `4.1%`)、Sync 0009 新增 `62`(删除 `11` / 改类 `0`)、owners `631`(单件 `95%`),当前 **8 张单卡全部 ★★★**。数据截止 `edb224dca`(2026-12-19)。

> 写作顺序:单卡先写 `它替谁解决什么问题 / 适用面 / 业务价值`,再进八段;规范见 [`../_view/WRITING.md`](../_view/WRITING.md)。
>
> 通用纪律(底线、八段模板、默认门槛、七步同步)只在 [`../AGENTS.md`](../AGENTS.md);本文件只写**本册特有的判断线索**,不重复通则。

## 分型(会随生态重划)

`host-backed`(外部系统适配)/ `local-store`(本地存储)/ `context-shaping`(上下文整形)。

## 本册特有的判断线索

- **宿主背书是最大陷阱**:头部星标(`hindsight` 74,993★、`OpenViking` 43,854★,2026-12-19 实测)属于主项目。能用的替代证据是扩散候选与逐条判定、npm 月下载(如 `hindsight` 106,405/月、`OpenViking` 43,981/月、`dsh-mnemon` 169,218/月),以及“是否共用同一份配置/服务键/存储布局”。
- **收敛可能发生在服务端/配置层或 Cordis 控制面,不在单一工具名层**。判断“是否成标准”要问:衍生者接的是哪一层?共用配置/bank(`hindsight`)、消费 Cordis 服务键(`mnemon` / `OpenViking`)或读写共享队列的算真耦合;只照文档另写格式的只是参照物。
- **隐私先于能力**:外部后端默认配置差异极大(`hindsight` 默认 Cloud 上传、`OpenViking` 默认回退本地 1933 但支持远端与离线明文队列、`MisakaNet` 记查询前 80 字符),必须先核实数据落点再评能力。

## 刷新

数字随 `census.py`/`delta.py`;衍生先用 `delta.py` ③b 的候选分层,再用 `grep -ril <token> data/plugins/` 逐条判定。本册 8 张单卡(含 `OpenViking`)现已全部升至 ★★★ 源码级;后续新增卡优先看:扩散候选继续上升者、以及高星/高下载原生新苗子(如 `dsh-meow-memory`、`dsh-memory-bond`、`horon`)。
