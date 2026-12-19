#!/usr/bin/env node
// `_digested/` 与 `_faq_on_digested/` 自校验：严格 UTF-8、LF 换行与单个结尾换行、
// Markdown 相对链接与锚点（含同文件 #锚点）、卡片 frontmatter / 八段 / 读者优先三节、
// `_data/{cards,summary}.json` 完整同步与时间一致性、子分类 README 全卡覆盖、
// SVG 证据级一致性，以及未说明 `no-live-repo` 拦截。
// `_leverage/` 有自己独立的校验器（`node _leverage/verify.mjs`），本文件不覆盖它。
// 用法：node _digested/verify.mjs   （在仓库根执行）

import { readdirSync, readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const repoRoot = resolve(here, '..');
const roots = ['_digested', '_faq_on_digested'];

const failures = [];
function fail(file, line, msg) {
  const loc = line == null ? file : `${file}:${line}`;
  failures.push(`${loc}  ${msg}`);
}

// ---------- 收集文件 ----------
const mdFiles = [];
for (const root of roots) {
  (function walk(dir) {
    for (const name of readdirSync(join(repoRoot, dir), { withFileTypes: true })) {
      const rel = join(dir, name.name);
      if (name.isDirectory()) walk(rel);
      else if (name.name.endsWith('.md')) mdFiles.push(rel);
    }
  })(root);
}

// ---------- 内容检查 ----------
const headingsByFile = new Map(); // rel -> Set(slug)
const textsByFile = new Map();    // rel -> 原文，供卡片/SVG 契约复用
const warnings = [];

function githubSlug(text) {
  return text
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s-]/gu, '') // 保留文字、数字、空格与连字符（匹配 GitHub slug）
    .replace(/ /g, '-');
}

function legacySlug(text) {
  return text
    .trim()
    .toLowerCase()
    .replace(/[\p{P}\p{S}]/gu, '')
    .replace(/ /g, '-');
}

for (const rel of mdFiles) {
  const raw = readFileSync(join(repoRoot, rel));
  let text;
  try {
    text = new TextDecoder('utf-8', { fatal: true }).decode(raw);
  } catch {
    fail(rel, null, '不是严格 UTF-8');
    continue;
  }
  const crLine = text.split('\n').findIndex((l) => l.endsWith('\r')) + 1;
  if (crLine > 0) fail(rel, crLine, '含 CR，应为 LF');
  if (!text.endsWith('\n')) fail(rel, null, '缺结尾换行');
  else if (text.endsWith('\n\n')) fail(rel, null, '结尾多余空行');

  const slugs = new Set();
  let inFence = false;
  text.split('\n').forEach((line) => {
    if (/^(```|~~~)/.test(line.trim())) {
      inFence = !inFence;
      return;
    }
    if (!inFence && /^#{1,6} /.test(line)) {
      const title = line.slice(line.indexOf(' ') + 1);
      slugs.add(githubSlug(title));
      slugs.add(legacySlug(title));
    }
  });
  headingsByFile.set(rel, slugs);
  textsByFile.set(rel, text);
}

function checkLink(fromRel, line, target) {
  if (/^(https?:|mailto:|$)/.test(target)) return;
  let pathPart = target;
  let anchor = '';
  const hash = target.indexOf('#');
  if (hash >= 0) {
    anchor = decodeURIComponent(target.slice(hash + 1));
    pathPart = target.slice(0, hash);
  }
  if (!pathPart) {
    if (anchor) {
      const slugs = headingsByFile.get(fromRel);
      if (slugs && !slugs.has(anchor)) fail(fromRel, line, `页内锚点不存在：#${anchor}`);
    }
    return;
  }
  const abs = resolve(dirname(join(repoRoot, fromRel)), decodeURIComponent(pathPart));
  if (!abs.startsWith(repoRoot)) return fail(fromRel, line, `链接逃出仓库：${target}`);
  try {
    readFileSync(abs);
  } catch {
    return fail(fromRel, line, `链接目标不存在：${target}`);
  }
  if (anchor && abs.endsWith('.md')) {
    const key = abs.startsWith(repoRoot + '/') ? abs.slice(repoRoot.length + 1) : abs;
    const slugs = headingsByFile.get(key);
    if (slugs && !slugs.has(anchor)) fail(fromRel, line, `锚点不存在：${target}`);
  }
}

for (const rel of mdFiles) {
  const text = textsByFile.get(rel);
  if (!text) continue;
  let inFence = false;
  text.split('\n').forEach((line, i) => {
    if (/^(```|~~~)/.test(line.trim())) {
      inFence = !inFence;
      return;
    }
    if (!inFence) {
      for (const m of line.matchAll(/\[[^\]]*\]\(([^)\s]+)(?: "[^"]*")?\)/g)) {
        checkLink(rel, i + 1, m[1]);
      }
    }
  });
}

// ---------- 卡片契约：frontmatter / 八段 / 读者优先三节 / 证据等级 ----------
const CARD_RE = /^_digested\/view_([^/]+)\/([^/]+)\/([0-9]{2}-[^/]+\.md)$/;
const ALLOWED_STATUS = new Set(['active', 'watch', 'stale', 'deprecated', 'frozen', 'archived']);
const REQUIRED_H2 = [
  '一屏事实', '它到底是什么', '怎么接进 DSH', '关键实现',
  '为什么它突出', '代价与边界', '可信度与复现', '待验证',
];
const WRITING_TOP3_H2 = [
  '它替谁解决什么问题', '适用面', '业务价值',
];
const WRITING_ENFORCE_SINCE = '2026-11-25';
const COMMIT_RE = /^[0-9a-f]{7,40}$/i;
const cards = new Map(); // rel -> meta

function parseFrontmatter(text) {
  if (!text.startsWith('---\n')) return null;
  const end = text.indexOf('\n---\n', 4);
  if (end < 0) return null;
  const meta = {};
  for (const line of text.slice(4, end).split('\n')) {
    const m = line.match(/^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$/);
    if (m) meta[m[1]] = m[2].trim();
  }
  return meta;
}

for (const rel of mdFiles) {
  const m = rel.match(CARD_RE);
  if (!m) continue;
  const text = textsByFile.get(rel) || '';
  const meta = parseFrontmatter(text);
  if (!meta) {
    fail(rel, 1, '卡片缺 frontmatter（必须以 --- 开头）');
    continue;
  }
  cards.set(rel, meta);
  for (const key of ['kind', 'domain', 'subcategory', 'repo', 'evidence', 'status', 'asof']) {
    if (!meta[key]) fail(rel, 1, `frontmatter 缺 ${key}`);
  }
  if (!['card', 'reference'].includes(meta.kind)) {
    fail(rel, 1, `kind 非法：${meta.kind}`);
  }
  if (meta.domain !== m[1]) fail(rel, 1, `domain=${meta.domain} 与路径 ${m[1]} 不一致`);
  if (meta.subcategory !== m[2]) fail(rel, 1, `subcategory=${meta.subcategory} 与路径 ${m[2]} 不一致`);
  if (!/^[^\s/]+\/[^\s/]+$/.test(meta.repo || '')) fail(rel, 1, `repo 非法：${meta.repo}`);
  if (!/^[1-3]$/.test(meta.evidence || '')) fail(rel, 1, `evidence 非法：${meta.evidence}`);
  if (meta.evidence === '3' && !COMMIT_RE.test(meta.commit || '')) {
    fail(rel, 1, '★★★ 卡缺合法 commit');
  }
  if (meta.kind === 'card' && meta.evidence !== '3' && !COMMIT_RE.test(meta.commit || '')) {
    fail(rel, 1, 'kind=card 且非 ★★★ 缺参考 commit（或改标 kind: reference）');
  }
  if (!ALLOWED_STATUS.has(meta.status)) fail(rel, 1, `status 非法：${meta.status}`);
  if (!/^20\d{2}-\d{2}-\d{2}$/.test(meta.asof || '')) fail(rel, 1, `asof 非法：${meta.asof}`);
  if (meta.kind === 'card') {
    const h2 = [...text.matchAll(/^## (.+)$/gm)].map((x) => x[1].trim());
    for (const req of REQUIRED_H2) {
      if (!h2.some((h) => h.startsWith(req))) fail(rel, 1, `卡片缺小节：## ${req}`);
    }
    if ((meta.asof || '') >= WRITING_ENFORCE_SINCE) {
      const factIdx = h2.findIndex((h) => h.startsWith('一屏事实'));
      for (const req of WRITING_TOP3_H2) {
        const idx = h2.findIndex((h) => h.startsWith(req));
        if (idx < 0) fail(rel, 1, `新卡(asof>=${WRITING_ENFORCE_SINCE})缺读者优先小节：## ${req}`);
        else if (factIdx >= 0 && idx > factIdx) {
          fail(rel, 1, `读者优先小节 ## ${req} 必须位于 ## 一屏事实 之前`);
        }
      }
    }
  }
}

// ---------- `_data/cards.json` 与 `summary.json` 必须与 frontmatter 完整同步 ----------
let dataCards = [];
try {
  dataCards = JSON.parse(readFileSync(join(repoRoot, '_digested/_data/cards.json'), 'utf8'));
} catch (err) {
  fail('_digested/_data/cards.json', null, `读不到或不是 JSON：${err.message}`);
}
const dataByPath = new Map(dataCards.map((c) => [c.path, c]));
const META_KEYS = ['kind', 'domain', 'subcategory', 'repo', 'commit', 'evidence', 'status', 'asof'];
for (const [rel, meta] of cards) {
  const key = rel.slice('_digested/'.length);
  const data = dataByPath.get(key);
  if (!data) {
    fail(rel, null, '`_data/cards.json` 缺这张卡；改完 frontmatter 后跑 view_data.py');
    continue;
  }
  for (const k of META_KEYS) {
    if (String(data[k] ?? '') !== String(meta[k] ?? '')) {
      fail(rel, null, `\`_data/cards.json\` 的 ${k}=${data[k]} 与 frontmatter ${meta[k]} 不一致；跑 view_data.py`);
    }
  }
}
for (const data of dataCards) {
  if (!cards.has(`_digested/${data.path}`)) {
    fail('_digested/_data/cards.json', null, `多出非卡片：${data.path}`);
  }
  if (Array.isArray(data.flags)) {
    for (const fl of data.flags) {
      if (fl.startsWith('future-pushed-at')) {
        fail('_digested/_data/cards.json', null, `${data.path} 存在时间倒挂标记 ${fl}（快照 asof 早于 pushed_at）`);
      }
    }
    if (data.flags.includes('no-live-repo')) {
      if (!['archived', 'frozen'].includes(data.status)) {
        fail(`_digested/${data.path}`, null, '缺实时快照(no-live-repo)且状态非 archived/frozen；请核实 404/更名并更新状态或重跑 live_probe.py');
      }
    }
  }
}

try {
  const summary = JSON.parse(readFileSync(join(repoRoot, '_digested/_data/summary.json'), 'utf8'));
  if (summary.cards !== cards.size) {
    fail('_digested/_data/summary.json', null, `cards=${summary.cards} 与实际卡片数 ${cards.size} 不一致；跑 view_data.py`);
  }
  const actualByDomain = {};
  const actualByStatus = {};
  const actualByEvidence = {};
  let maxAsof = '';
  for (const meta of cards.values()) {
    actualByDomain[meta.domain] = (actualByDomain[meta.domain] || 0) + 1;
    actualByStatus[meta.status] = (actualByStatus[meta.status] || 0) + 1;
    actualByEvidence[meta.evidence] = (actualByEvidence[meta.evidence] || 0) + 1;
    if ((meta.asof || '') > maxAsof) maxAsof = meta.asof;
  }
  for (const [field, actual] of [
    ['by_domain', actualByDomain],
    ['by_status', actualByStatus],
    ['by_evidence', actualByEvidence],
  ]) {
    const obj = summary[field] || {};
    const keys = new Set([...Object.keys(obj), ...Object.keys(actual)]);
    for (const k of keys) {
      if (obj[k] !== actual[k]) {
        fail('_digested/_data/summary.json', null, `${field}.${k}=${obj[k]} 与实际 ${actual[k]} 不一致；跑 view_data.py`);
      }
    }
  }
  if (summary.asof_cards !== maxAsof) {
    fail('_digested/_data/summary.json', null, `asof_cards=${summary.asof_cards} 与卡片最大 asof=${maxAsof} 不一致；跑 view_data.py`);
  }
} catch (err) {
  fail('_digested/_data/summary.json', null, `读不到或不是 JSON：${err.message}`);
}

// ---------- 视图四块板与领域册生长闭环检查 ----------
for (const board of ['README.md', '01-emerging.md', '02-heat-map.md', '03-anchors.md', '04-leverage.md']) {
  const rel = `_digested/_view/${board}`;
  if (!textsByFile.has(rel)) fail(rel, null, `缺少 _view/ 固定板文件：${board}`);
}

const viewReadmeText = textsByFile.get('_digested/_view/README.md') || '';
const rootIndexText = textsByFile.get('_digested/00-index.md') || '';

// ---------- 自动发现领域册（view_*） ----------
const domains = readdirSync(join(repoRoot, '_digested'), { withFileTypes: true })
  .filter((d) => d.isDirectory() && d.name.startsWith('view_'))
  .map((d) => d.name.slice('view_'.length))
  .sort();

for (const domain of domains) {
  const readmeRel = `_digested/view_${domain}/README.md`;
  const agentsRel = `_digested/view_${domain}/AGENTS.md`;
  if (!textsByFile.has(readmeRel)) {
    fail(readmeRel, null, `领域册 view_${domain} 缺少 README.md`);
  }
  const agentsText = textsByFile.get(agentsRel);
  if (!agentsText) {
    fail(agentsRel, null, `领域册 view_${domain} 缺少 AGENTS.md`);
  } else if (!agentsText.includes('WRITING.md')) {
    fail(agentsRel, null, `view_${domain}/AGENTS.md 必须指向 _view/WRITING.md`);
  }
  if (!viewReadmeText.includes(`view_${domain}/README.md`)) {
    fail('_digested/_view/README.md', null, `领域册 view_${domain} 未登记到 _view/README.md`);
  }
  if (!rootIndexText.includes(`view_${domain}/`)) {
    fail('_digested/00-index.md', null, `领域册 view_${domain} 未登记到 _digested/00-index.md`);
  }

  // 子分类 README 必须链接本子分类下的全部卡片
  const domainDir = join(repoRoot, '_digested', `view_${domain}`);
  for (const sub of readdirSync(domainDir, { withFileTypes: true })) {
    if (!sub.isDirectory()) continue;
    const subReadmeRel = `_digested/view_${domain}/${sub.name}/README.md`;
    const subText = textsByFile.get(subReadmeRel);
    if (!subText) {
      fail(subReadmeRel, null, `子分类缺 README.md`);
      continue;
    }
    const subCards = [...cards.keys()].filter((rel) =>
      rel.startsWith(`_digested/view_${domain}/${sub.name}/`));
    for (const cardRel of subCards) {
      const fileName = cardRel.split('/').pop();
      if (!subText.includes(fileName)) {
        fail(subReadmeRel, null, `子分类 README 未链接成员卡：${fileName}`);
      }
    }
  }
}

// ---------- SVG 契约：每个卡必须上图谱，且证据级一致 ----------
for (const domain of domains) {
  const mapRel = `_digested/view_${domain}/plugin-map.svg`;
  let svg;
  try {
    svg = readFileSync(join(repoRoot, mapRel), 'utf8');
  } catch {
    fail(mapRel, null, '缺少领域图谱');
    continue;
  }
  const links = new Map();
  for (const mm of svg.matchAll(/<a[^>]*href="([^"]+\.md)"[^>]*>([\s\S]*?)<\/a>/g)) {
    const href = mm[1];
    if (href.endsWith('README.md')) continue;
    const target = resolve(dirname(join(repoRoot, mapRel)), href);
    if (!target.startsWith(repoRoot)) {
      fail(mapRel, null, `SVG 链接逃出仓库：${href}`);
      continue;
    }
    const key = target.slice(repoRoot.length + 1);
    const plain = mm[2].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
    const ev = plain.match(/★{1,3}/);
    if (!ev) {
      fail(mapRel, null, `SVG 卡片缺证据级：${href}`);
      continue;
    }
    if (links.has(key)) fail(mapRel, null, `SVG 重复链接：${href}`);
    links.set(key, ev[0].length);
  }
  for (const [rel, meta] of cards) {
    if (!rel.startsWith(`_digested/view_${domain}/`)) continue;
    if (!links.has(rel)) {
      fail(rel, null, `卡片未出现在 ${mapRel}`);
    } else if (links.get(rel) !== Number(meta.evidence)) {
      fail(rel, null, `SVG 证据级 ${links.get(rel)} 与 frontmatter ${meta.evidence} 不一致`);
    }
  }
  for (const key of links.keys()) {
    if (!cards.has(key)) fail(mapRel, null, `SVG 指向非卡片：${key.slice('_digested/'.length)}`);
  }
}

// ---------- 领域册的“全部 ★★★ / 均为 ★★★”必须真的全 3 星 ----------
for (const domain of domains) {
  const readme = `_digested/view_${domain}/README.md`;
  const text = textsByFile.get(readme) || '';
  if (!/(全部|均为)\s*★★★/.test(text)) continue;
  const weak = [...cards].filter(([rel, meta]) =>
    rel.startsWith(`_digested/view_${domain}/`) && meta.evidence !== '3');
  for (const [rel] of weak) {
    fail(readme, null, `写了“全部/均为 ★★★”，但 ${rel} 是非 ★★★ 卡`);
  }
}

if (warnings.length) {
  console.warn(`⚠ ${warnings.length} 条提醒`);
  for (const w of warnings) console.warn('  ' + w);
}
if (failures.length) {
  console.error(`✗ ${failures.length} 个问题`);
  for (const f of failures) console.error('  ' + f);
  process.exit(1);
}
console.log(`✓ ${mdFiles.length} 个 Markdown 文件全部通过`);
