#!/usr/bin/env node
// 跨树对齐门禁：同时校验 `_digested/`、`_faq_on_digested/`、`_leverage/` 与仓库真实基线的一致性。
// 仅读本地文件，零网络；任何红灯表示跨目录漂移尚未闭合。
// 用法：node _digested/check-alignment.mjs

import { readdirSync, readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const repoRoot = resolve(here, '..');
const failures = [];

function fail(scope, msg) {
  failures.push(`[${scope}] ${msg}`);
}

function read(rel) {
  return readFileSync(join(repoRoot, rel), 'utf8');
}

// 1. 仓库真实条目总数
const pluginCount = readdirSync(join(repoRoot, 'data/plugins')).filter((f) => f.endsWith('.yml')).length;
const countStr = String(pluginCount);
const countComma = pluginCount.toLocaleString('en-US');
function hasCount(text) {
  return text.includes(countStr) || text.includes(countComma);
}

for (const rel of [
  '_digested/00-index.md',
  '_digested/_coverage/00-index.md',
  '_digested/ecosystem/00-map.md',
  '_digested/_view/README.md',
  '_faq_on_digested/00-index.md',
]) {
  const txt = read(rel);
  if (!hasCount(txt)) {
    fail(rel, `未包含当前仓库真实条目总数 ${pluginCount}`);
  }
}

// 2. `_digested/00-index.md` 导航表卡数必须与 `_data/summary.json` 一致
const summary = JSON.parse(read('_digested/_data/summary.json'));
const rootIndex = read('_digested/00-index.md');
for (const [domain, count] of Object.entries(summary.by_domain || {})) {
  const rowRe = new RegExp(`\\|\\s*${domain}\\s*\\|[^|]+\\|\\s*${count}\\s*\\|`);
  if (!rowRe.test(rootIndex)) {
    fail('_digested/00-index.md', `领域导航表 ${domain} 卡数未对齐实际 ${count}`);
  }
}

// 3. 全部 cards.json 卡片均应满足 WRITING.md 新基线（零 legacy 旧卡）
const cards = JSON.parse(read('_digested/_data/cards.json'));
const legacy = cards.filter((c) => (c.asof || '') < '2026-11-25');
if (legacy.length > 0) {
  fail('_digested/_data/cards.json', `仍有 ${legacy.length} 张未回填 WRITING.md 的旧卡(asof < 2026-11-25)`);
}

// 4. `_digested/_coverage/00-index.md` 必须覆盖 `_leverage/` 全部 4 册，且不得留旧 3 板/旧脚本计数
const coverage = read('_digested/_coverage/00-index.md');
for (const book of ['leverage/', 'leverage-agent-collaboration', 'leverage-reshape-product', 'leverage-lifecycle']) {
  if (!coverage.includes(book)) {
    fail('_digested/_coverage/00-index.md', `覆盖矩阵漏列 _leverage/${book}`);
  }
}
if (coverage.includes('_view/(三块板)')) {
  fail('_digested/_coverage/00-index.md', '仍写 `_view/(三块板)`，应为四块板');
}

// 5. `_faq_on_digested/02_superagent-dependents/` 必须单向指向 `_digested/view_proactive_agent/`
for (const rel of [
  '_faq_on_digested/00-index.md',
  '_faq_on_digested/02_superagent-dependents/answer.md',
]) {
  const txt = read(rel);
  if (!txt.includes('view_proactive_agent')) {
    fail(rel, '未指向持续维护单源 `_digested/view_proactive_agent/`');
  }
}

// 6. `_leverage/` 四册 README 必须刷新到本轮对齐周期（updated >= 2026-12-01）
for (const rel of [
  '_leverage/leverage/README.md',
  '_leverage/leverage-agent-collaboration/README.md',
  '_leverage/leverage-reshape-product/README.md',
  '_leverage/leverage-lifecycle/README.md',
]) {
  const txt = read(rel);
  const m = txt.match(/^updated:\s*(\d{4}-\d{2}-\d{2})/m);
  if (!m || m[1] < '2026-12-01') {
    fail(rel, `updated=${m ? m[1] : '缺失'}，仍停留在旧时间胶囊`);
  }
}

// 7. 严禁“5% 缺中文”假结论残留（census.py 撇号 bug 产物）
for (const rel of [
  '_digested/ecosystem/00-map.md',
  '_digested/mechanics/registry-data/00-map.md',
  '_digested/_coverage/00-index.md',
]) {
  const txt = read(rel);
  if (/本轮新进条目约\s*5%\s*缺中文|中文描述齐备\s*14060\/14730/.test(txt)) {
    fail(rel, '仍残留由 census.py 撇号 bug 制造的“5% 缺中文”错误结论');
  }
}

// 8. 严禁 Book 3 与 Book 4 已知硬矛盾残留
const b3Horizon = read('_leverage/leverage-reshape-product/horizon.md');
if (b3Horizon.includes('启动是全有或全无')) {
  fail('_leverage/leverage-reshape-product/horizon.md', '仍保留已被 Book 4 E8 证伪的“启动是全有或全无”');
}
const b3Context = read('_leverage/leverage-reshape-product/plugin/31_驾驶舱-dsh-context.md');
if (b3Context.includes('无构建、无重启')) {
  fail('_leverage/leverage-reshape-product/plugin/31_驾驶舱-dsh-context.md', '仍保留已被 Book 4 E13 证伪的“无构建、无重启”');
}

if (failures.length) {
  console.error(`✗ 跨树对齐门禁发现 ${failures.length} 个未闭合项：`);
  for (const f of failures) console.error('  ' + f);
  process.exit(1);
}
console.log(`✓ 跨树对齐门禁全部通过（仓库 ${pluginCount} 条 / ${cards.length} 卡 / 四册已对齐）`);
