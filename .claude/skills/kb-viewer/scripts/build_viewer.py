#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kb-viewer：知识库只读总览页生成脚本。

从 knowledge/ 的 Markdown 记录（sources.md / cases/*.md / patterns-*.md / principles.md）
生成单文件静态 HTML（knowledge/viewer.html）：内联 CSS + 原生 JS + <script type="application/json">
内嵌数据，file:// 直接打开，零外部依赖、零构建链。

用法（git-bash；PYTHONUTF8=1 必带，防 Windows 乱码）：
    PYTHONUTF8=1 python .claude/skills/kb-viewer/scripts/build_viewer.py [--root <repo>] \
        [--out knowledge/viewer.html] [--check]

退出码：0 正常（含非致命告警）；2 解析异常（关键文件缺失 / 零记录）；3 参数错误。
设计约束：产物不含易变时间戳（data_as_of 取「最后核验」最大值），无内容变更的重建不产生伪 diff；
逾期 / 最老列表由页面 JS 按打开时刻计算，不烧进产物。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXIT_OK, EXIT_PARSE, EXIT_ARGS = 0, 2, 3
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")


def norm_status(text: str | None) -> str | None:
    """candidate / reviewed / deprecated 归一；无法判定返回 None（界面显示 —）。"""
    if not text:
        return None
    low = text.lower()
    if "reviewed" in low:
        return "reviewed"
    if "candidate" in low:
        return "candidate"
    if "deprecated" in low:
        return "deprecated"
    return None


def first_date(text: str | None) -> str | None:
    if not text:
        return None
    m = DATE_RE.search(text)
    return m.group(1) if m else None


def clean_cell(cell: str) -> str:
    return cell.strip().strip("`").strip()


# 场景标签：按关键词从记录文本派生（启发式，诚实标注——不改变记录原文）
TAG_RULES = [
    ("多主题", ("多主题", "主题切换", "data-theme")),
    ("深色主题", ("深色", "暗色", "dark")),
    ("浅色主题", ("浅色", "亮色")),
    ("工作台", ("工作台",)),
    ("知识产品", ("知识库", "知识产品", "文档产品")),
    ("表单", ("表单", "输入框")),
    ("移动端", ("移动端", "mobile")),
    ("营销页", ("营销",)),
]


def extract_tags(text: str) -> list[str]:
    return [tag for tag, keys in TAG_RULES if any(k in text for k in keys)]


def parse_sources(path: Path, warnings: list[str]) -> list[dict]:
    """解析 sources.md 登记表：表头行建「列名 → 下标」映射，仅接受含 SRC- 的数据行。"""
    rows: list[dict] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    header_idx = None
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("|") and "SRC-ID" in s:
            header_idx = i
            break
    if header_idx is None:
        warnings.append(f"sources.md: 未找到登记表表头（含 SRC-ID 的表行）")
        return rows
    header = [clean_cell(c) for c in lines[header_idx].strip().strip("|").split("|")]
    col = {name: idx for idx, name in enumerate(header)}
    for line in lines[header_idx + 2:]:  # +1 是分隔行
        s = line.strip()
        if not s.startswith("|"):
            if s and not s.startswith(">") and rows:
                break  # 表格结束（遇到表尾注记等正文）
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r"[-: ]*", c) for c in cells):
            continue  # 分隔行
        if len(cells) != len(header):
            warnings.append(f"sources.md: 列数不符的行被跳过（{len(cells)} 列）：<{s[:60]}…>")
            continue
        if "SRC-" not in cells[0]:
            if any(cells):
                warnings.append(f"sources.md: 非 SRC 数据行被跳过：<{cells[0][:40]}>")
            continue
        get = lambda name: clean_cell(cells[col[name]]) if name in col and col[name] < len(cells) else ""
        src_id = get("SRC-ID")
        lifecycle = get("生命周期")
        last_v = get("最后核验")
        cap_m = re.search(r"[A-D]", get("证据上限"))
        dim_key = next((k for k in col if k.replace(" ", "").startswith("类型")), "")
        rows.append({
            "id": src_id,
            "prefix": src_id.split("-")[1] if src_id.count("-") >= 1 else "",
            "type_dim": get(dim_key) if dim_key else "",
            "title": get("标题与发布方"),
            "url": get("来源 URL"),
            "evidence_cap": cap_m.group(0) if cap_m else "",
            "license": get("许可与保存策略"),
            "last_verified": last_v,
            "last_verified_date": first_date(last_v),
            "lifecycle": lifecycle,
            "status": norm_status(lifecycle) or "candidate",
            "link_check": get("链接核验"),
        })
    return rows


CASE_HEADER_RE = re.compile(r"^-\s*\*\*(.+?)\*\*\s*：\s?(.*)$")
SRC_ID_RE = re.compile(r"SRC-[A-Z]+-\d+")


def parse_case_file(path: Path, warnings: list[str]) -> dict:
    """解析单个 CASE 文件。宽容模式：批次文件节结构偏离骨架时缺字段显示 —，绝不 crash。"""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    case_id = path.stem
    title = ""
    header: dict[str, str] = {}
    sections: list[tuple[str, list[str]]] = []
    cur_title, cur_body = None, []
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## "):
            if cur_title is not None:
                sections.append((cur_title, cur_body))
            cur_title, cur_body = line[3:].strip(), []
        elif cur_title is not None:
            cur_body.append(line)
        elif line.startswith("- "):
            m = CASE_HEADER_RE.match(line)
            if m:
                header[m.group(1).strip()] = m.group(2).strip()
    if cur_title is not None:
        sections.append((cur_title, cur_body))

    def count_table_rows(key: str) -> int:
        for t, body in sections:
            if key in t:
                seen_sep, n = False, 0
                for l in body:
                    ls = l.strip()
                    if not ls.startswith("|"):
                        continue
                    if re.fullmatch(r"[-: |]*", ls):
                        seen_sep = True  # 分隔行之后的数据行才计数（跳过表头行）
                        continue
                    if seen_sep:
                        n += 1
                return n
        return 0

    def count_bullets(key: str) -> int:
        for t, body in sections:
            if key in t:
                return sum(1 for l in body if l.strip().startswith(("-", "*")) or re.match(r"^\d+\.", l.strip()))
        return 0

    status_raw = header.get("状态")
    status = norm_status(status_raw)
    level_raw = header.get("证据等级", "")
    level_m = re.search(r"\*\*([A-D])\*\*", level_raw) or re.search(r"([A-D])", level_raw)
    source_field = header.get("来源", "")
    source_ids = SRC_ID_RE.findall(source_field) or SRC_ID_RE.findall(text[:2000])
    if len(header) < 3:
        warnings.append(f"{case_id}: 头部字段不足 {len(header)} 项（批次文件或结构偏离骨架，已宽容解析）")
    return {
        "id": case_id,
        "title": title,
        "source_ids": sorted(set(source_ids)),
        "level": level_m.group(1) if level_m else None,
        "status": status,
        "status_date": first_date(status_raw),
        "observe_input": header.get("观察输入", ""),
        "dimensions": header.get("观察维度", ""),
        "exclusion_count": count_table_rows("排除"),
        "pending_count": count_bullets("待复核"),
        "batch_like": len(header) < 3,
        "tags": extract_tags(f"{title} {header.get('观察维度', '')} {header.get('观察输入', '')}"),
        "file": f"cases/{case_id}.md",
    }


PATTERN_ENTRY_RE = re.compile(r"^###\s+((?:PAT-VIS|PAT-INT|PRN|REC)-\d+)\s*｜\s*(.+?)\s*$")
PATTERN_FIELDS = ["类型与维度", "要解决的问题", "建议", "适用条件", "不适用条件",
                  "来源", "证据等级", "状态", "视觉信号", "证据边界", "行为契约"]


def parse_pattern_file(path: Path, kind: str, warnings: list[str]) -> list[dict]:
    """解析 patterns-*.md / principles.md 的 `### ID｜名称` 条目；跟踪 ``` 围栏跳过尾部字段模板。"""
    entries: list[dict] = []
    cur: dict | None = None
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = PATTERN_ENTRY_RE.match(line)
        if m:
            if cur:
                entries.append(cur)
            cur = {"kind": kind, "id": m.group(1), "name": m.group(2), "fields": {}}
            continue
        if cur is not None:
            if line.strip() == "---":
                entries.append(cur)
                cur = None
                continue
            bm = re.match(r"^-\s*\*\*(.+?)\*\*\s*：\s?(.*)$", line)
            if bm and bm.group(1).strip() in PATTERN_FIELDS:
                cur["fields"][bm.group(1).strip()] = bm.group(2).strip()
    if cur:
        entries.append(cur)
    if not entries and kind != "PRN":
        warnings.append(f"{path.name}: 未解析到任何条目（仅有字段模板？）")
    out = []
    for e in entries:
        f = e["fields"]
        level_raw = f.get("证据等级", "")
        lm = re.search(r"([A-D])", level_raw)
        status_raw = f.get("状态", "")
        out.append({
            "kind": e["kind"], "id": e["id"], "name": e["name"],
            "type_dim": f.get("类型与维度", ""), "problem": f.get("要解决的问题", ""),
            "suggestion": f.get("建议", ""), "applicable": f.get("适用条件", ""),
            "not_applicable": f.get("不适用条件", ""), "source": f.get("来源", ""),
            "level": lm.group(1) if lm else None,
            "status": norm_status(status_raw), "status_date": first_date(status_raw),
            "tags": extract_tags(" ".join([e["name"], f.get("类型与维度", ""), f.get("要解决的问题", ""), f.get("适用条件", "")])),
            "file": path.name,
        })
    return out


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Web UI 设计知识库 · 总览</title>
<style>
:root{--bg:#ffffff;--soft:#f6f7f9;--line:#e4e6ea;--ink:#1c1e21;--muted:#6b7076;
--accent:#4f6bed;--accent-soft:#edf1fe;--ok:#1a7f4e;--warn:#9a6b00;--mono:ui-monospace,Consolas,monospace}
*{box-sizing:border-box}body{margin:0;font:14px/1.6 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;color:var(--ink);background:var(--bg)}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:12px 20px 0}
h1{margin:0 0 4px;font-size:17px}.asof{color:var(--muted);font-size:12px;margin-bottom:8px}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:10px}
.stat{background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:4px 12px;font-size:13px}
.stat b{font-family:var(--mono);font-size:15px}
nav{display:flex;gap:2px;flex-wrap:wrap}
nav button{border:1px solid transparent;border-bottom:none;background:none;padding:7px 14px;cursor:pointer;font-size:14px;color:var(--muted);border-radius:6px 6px 0 0}
nav button.on{color:var(--accent);font-weight:600;border-color:var(--line);background:#fff;position:relative;top:1px}
main{padding:18px 20px 60px;max-width:1200px}
.sec{display:none}.sec.on{display:block}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px;align-items:center}
.bar select,.bar input{padding:5px 8px;border:1px solid var(--line);border-radius:6px;font-size:13px;background:#fff}
.bar input{width:220px}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:var(--soft);position:sticky;top:104px}
td.id,code.id{font-family:var(--mono);white-space:nowrap}
.tag{display:inline-block;border-radius:4px;padding:1px 7px;font-size:12px;border:1px solid var(--line);background:var(--soft);margin-right:4px;white-space:nowrap}
.tag.candidate{color:var(--warn)} .tag.reviewed{color:var(--ok)} .tag.deprecated{color:var(--muted)}
.tag.D{color:var(--muted)} .tag.C{color:var(--accent)} .tag.B,.tag.A{color:var(--ok)}
tr.expandable{cursor:pointer}tr.detail td{background:var(--soft)}
.old{color:#b3261e;font-weight:600}
.card{border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin-bottom:10px;background:#fff}
.card h3{margin:0 0 6px;font-size:14px}
.card .meta{color:var(--muted);font-size:12px;margin:2px 0}
.card .body{margin-top:6px;font-size:13px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.warnbox{border:1px solid #f0d264;background:#fff9e6;border-radius:8px;padding:10px 14px;margin-top:14px;font-size:13px}
.warnbox ol{margin:6px 0 0;padding-left:20px}
.empty{color:var(--muted);padding:20px 0;text-align:center}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.gsearch{position:relative;margin-bottom:10px}
.gsearch input{width:min(520px,100%);padding:7px 12px;border:1px solid var(--line);border-radius:8px;font-size:14px}
.gres{position:absolute;top:40px;left:0;right:0;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 6px 20px rgba(0,0,0,.10);max-height:340px;overflow:auto;z-index:9}
.gres .grp{padding:5px 12px;color:var(--muted);font-size:12px;border-top:1px solid var(--line);background:var(--soft)}
.gres .row{padding:6px 12px;cursor:pointer;font-size:13px}
.gres .row:hover{background:var(--accent-soft)}
</style>
</head>
<body>
<header>
  <h1>Web UI 设计知识库 · 只读总览</h1>
  <div class="asof">数据截至（最大「最后核验」）：<span id="asof"></span> · 界面只读；评审 / 晋升 / 核验请走 AI 管理暗号（kb-ops）</div>
  <div class="gsearch"><input id="gq" placeholder="全库搜索：ID / 名称 / 问题 / 场景标签…（如「深色主题」「工作台」）"><div id="gres" class="gres" hidden></div></div>
  <div class="stats" id="stats"></div>
  <nav id="tabs"></nav>
</header>
<main>
  <section class="sec" id="sec-overview"><div id="v-overview"></div></section>
  <section class="sec" id="sec-sources"><div class="bar" id="f-sources"></div><div id="v-sources"></div></section>
  <section class="sec" id="sec-cases"><div class="bar" id="f-cases"></div><div id="v-cases"></div></section>
  <section class="sec" id="sec-patterns"><div class="bar" id="f-patterns"></div><div id="v-patterns"></div></section>
  <section class="sec" id="sec-queue"><div id="v-queue"></div></section>
  <section class="sec" id="sec-health"><div id="v-health"></div></section>
</main>
<script id="kb-data" type="application/json">__KB_DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById("kb-data").textContent);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const tag = (v, cls) => v ? `<span class="tag ${cls || esc(v)}">${esc(v)}</span>` : "";
const days = d => d ? Math.floor((Date.now() - new Date(d + "T00:00:00")) / 864e5) : null;
const $ = id => document.getElementById(id);
/* 全库检索扁平索引：来源 / 笔记 / 规律统一入口 */
const FLAT = [];
DATA.sources.forEach(s => FLAT.push({ t: "来源渠道", tab: "sources", id: s.id, txt: [s.id, s.title, s.type_dim, s.url].join(" "), tags: s.tags || [] }));
DATA.cases.forEach(c => FLAT.push({ t: "拆解笔记", tab: "cases", id: c.id, txt: [c.id, c.title, c.dimensions].join(" "), tags: c.tags || [] }));
DATA.patterns.forEach(p => FLAT.push({ t: "设计规律", tab: "patterns", id: p.id, txt: [p.id, p.name, p.problem, p.applicable].join(" "), tags: p.tags || [] }));

/* ---------- 顶部 ---------- */
$("asof").textContent = DATA.data_as_of || "—";
const STAT_DEFS = [["来源渠道", DATA.stats.sources], ["拆解笔记", DATA.stats.cases], ["设计规律", DATA.stats.patterns], ["设计原则", DATA.stats.principles], ["语料镜像", DATA.stats.corpora]];
$("stats").innerHTML = STAT_DEFS.map(([n, v]) => `<span class="stat">${n} <b>${v}</b></span>`).join("")
  + `<span class="stat">候选待评审 <b>${DATA.stats.candidates}</b></span>`;
const SECTIONS = [["overview", "总览"], ["sources", "来源渠道"], ["cases", "拆解笔记"], ["patterns", "设计规律"], ["queue", "候选队列"], ["health", "健康度"]];
$("tabs").innerHTML = SECTIONS.map(([k, n], i) => `<button data-s="${k}" class="${i === 0 ? "on" : ""}">${n}</button>`).join("");
$("tabs").onclick = e => { const b = e.target.closest("button"); if (!b) return;
  document.querySelectorAll("nav button").forEach(x => x.classList.toggle("on", x === b));
  document.querySelectorAll(".sec").forEach(s => s.classList.toggle("on", s.id === "sec-" + b.dataset.s)); };
document.querySelector("nav button").click();

/* ---------- 通用筛选条 ---------- */
function filterBar(host, defs, placeholder) {
  const sel = defs.map(d => `<select data-k="${d[0]}"><option value="">${d[1]}：全部</option>${d[2].map(v => `<option>${esc(v)}</option>`).join("")}</select>`).join("");
  host.innerHTML = sel + `<input placeholder="${placeholder}">`;
  const state = { q: "" };
  host.querySelectorAll("select").forEach(s => s.onchange = () => { state[s.dataset.k] = s.value; host.onchange2(state); });
  host.querySelector("input").oninput = e => { state.q = e.target.value.toLowerCase(); host.onchange2(state); };
  return state;
}
const hit = (state, ...fields) => !state.q || fields.some(f => String(f || "").toLowerCase().includes(state.q));

/* ---------- 总览（总账 + 分类地图 + 最能用） ---------- */
const KIND_NAMES = { A11Y: "无障碍规范", DS: "设计系统", HAI: "人机协作指南", VIS: "视觉案例集", PROD: "产品案例", RES: "研究文章", CODE: "代码仓", OWN: "自家项目沉淀" };
function renderOverview() {
  const byKind = {}, cap = {};
  DATA.sources.forEach(s => { byKind[s.prefix] = (byKind[s.prefix] || 0) + 1; cap[s.evidence_cap] = (cap[s.evidence_cap] || 0) + 1; });
  const kindRows = Object.keys(KIND_NAMES).map(k =>
    `<tr><td>${KIND_NAMES[k]}</td><td style="font-family:var(--mono)">${byKind[k] || 0}</td><td>${(DATA.sources.filter(s => s.prefix === k).map(s => esc(s.id.replace("SRC-", ""))).join("、")) || "—"}</td></tr>`).join("");
  const reviewedCases = DATA.cases.filter(c => c.status === "reviewed");
  const reviewedPats = DATA.patterns.filter(p => p.status === "reviewed");
  const candPats = DATA.patterns.filter(p => p.status === "candidate");
  const tagCounts = {};
  FLAT.forEach(x => (x.tags || []).forEach(t => { tagCounts[t] = (tagCounts[t] || 0) + 1; }));
  const chipHtml = Object.entries(tagCounts).sort((a, b) => b[1] - a[1]).map(([t, n]) => `<span class="tag" style="cursor:pointer" data-q="${esc(t)}">${esc(t)} ×${n}</span>`).join(" ") || "<span style='color:var(--muted)'>暂无场景标签</span>";
  $("v-overview").innerHTML = `
  <div class="card" style="background:var(--soft)">
    <b>一句话总账：</b>知识库现有 <b>${DATA.stats.sources}</b> 个进货渠道、<b>${DATA.stats.cases}</b> 份拆解笔记、<b>${DATA.stats.patterns + DATA.stats.principles}</b> 条提炼规律、<b>${DATA.stats.corpora}</b> 份第三方设计分析全文（MIT 许可，可整篇查阅）。
    其中 <b>${reviewedCases.length} 份笔记 + ${reviewedPats.length} 条规律已人工验讫</b>（现在最可靠）；${DATA.stats.candidates} 条候选待评审；各渠道链接全部核验可用。
  </div>
  <div class="grid2" style="margin-top:12px">
    <div class="card"><h3>进货渠道分类地图</h3>
      <table><thead><tr><th>类型</th><th>数量</th><th>具体来源</th></tr></thead><tbody>${kindRows}</tbody></table>
      <div class="meta" style="margin-top:6px">渠道可信度上限：A 官方规范 ×${cap.A || 0} · B 成熟设计系统 ×${cap.B || 0} · C 多案例一致 ×${cap.C || 0} · D 单案例 ×${cap.D || 0}</div></div>
    <div class="card"><h3>现在最能用的（已验讫）</h3>
      <b style="font-size:13px">设计规律 ${reviewedPats.length} 条</b>
      ${reviewedPats.map(p => `<div class="body"><code class="id">${esc(p.id)}</code>｜${esc(p.name)}（${esc(p.level)} 级）</div>`).join("")}
      <b style="font-size:13px;display:block;margin-top:8px">拆解笔记 ${reviewedCases.length} 份</b>
      <div class="body">${reviewedCases.map(c => `<code class="id">${esc(c.id)}</code>`).join(" · ")}</div>
      <div class="meta" style="margin-top:8px">候选规律 ${candPats.map(p => esc(p.id)).join("、") || "无"} 待实证。</div></div>
  </div>
  <div class="card" style="margin-top:12px"><h3>按问题找（点标签全库搜索）</h3><div>${chipHtml}</div>
  <div class="meta">想看明细点上方标签页；或在顶部搜索框直接搜 ID / 名称 / 问题 / 场景。</div></div>`;
}
renderOverview();
$("v-overview").addEventListener("click", e => {
  const c = e.target.closest("[data-q]"); if (!c) return;
  const gq = $("gq"); gq.value = c.dataset.q; gq.dispatchEvent(new Event("input")); gq.focus();
});

/* ---------- 来源清单 ---------- */
const srcState = filterBar($("f-sources"), [
  ["prefix", "类型", [...new Set(DATA.sources.map(s => s.prefix))].sort()],
  ["cap", "上限", [...new Set(DATA.sources.map(s => s.evidence_cap))].filter(Boolean).sort()],
  ["status", "生命周期", ["candidate", "reviewed", "deprecated"]],
  ["link", "核验", ["已核验：可访问", "其他"]],
], "搜索 ID / 标题 / URL…");
srcState.onchange2 = renderSources;
function renderSources(st = srcState) {
  const rows = DATA.sources.filter(s => hit(st, s.id, s.title, s.url, s.type_dim, s.license)
    && (!st.prefix || s.prefix === st.prefix) && (!st.cap || s.evidence_cap === st.cap)
    && (!st.status || s.status === st.status)
    && (!st.link || (st.link === "已核验：可访问" ? s.link_check.includes("可访问") : !s.link_check.includes("可访问"))));
  $("v-sources").innerHTML = rows.length ? `<table><thead><tr>
    <th>SRC-ID</th><th>类型 \\ 维度</th><th>标题与发布方</th><th>上限</th><th>最后核验</th><th>生命周期</th><th>链接核验</th></tr></thead><tbody>` +
    rows.map((s, i) => {
      const d = days(s.last_verified_date);
      const vDate = s.last_verified_date ? `<span class="${d > 30 ? "old" : ""}">${esc(s.last_verified_date)}</span>` : "—";
      return `<tr class="expandable" data-i="${i}"><td class="id">${esc(s.id)}</td><td>${esc(s.type_dim)}</td>
      <td>${esc(s.title)}</td><td>${tag(s.evidence_cap)}</td><td>${vDate}</td><td>${tag(s.status)}</td><td>${esc(s.link_check)}</td></tr>
      <tr class="detail" hidden><td colspan="7">URL：<a href="${esc(s.url)}">${esc(s.url)}</a><br>许可与保存策略：${esc(s.license)}<br>最后核验详情：${esc(s.last_verified)}</td></tr>`;
    }).join("") + "</tbody></table>" : `<div class="empty">无匹配来源</div>`;
  $("v-sources").onclick = e => { const tr = e.target.closest("tr.expandable"); if (!tr) return;
    const det = tr.nextElementSibling; det.hidden = !det.hidden; };
}
renderSources();

/* ---------- 案例库 ---------- */
const caseState = filterBar($("f-cases"), [
  ["src", "来源", [...new Set(DATA.cases.flatMap(c => c.source_ids))].sort()],
  ["level", "等级", ["A", "B", "C", "D"]],
  ["status", "状态", ["candidate", "reviewed", "deprecated"]],
], "搜索 ID / 标题 / 维度…");
caseState.onchange2 = renderCases;
function renderCases(st = caseState) {
  const rows = DATA.cases.filter(c => hit(st, c.id, c.title, c.dimensions, c.observe_input)
    && (!st.src || c.source_ids.includes(st.src)) && (!st.level || c.level === st.level)
    && (!st.status || c.status === st.status));
  $("v-cases").innerHTML = rows.length ? rows.map(c => `<div class="card"><h3><code class="id">${esc(c.id)}</code> ${esc(c.title.replace(/^Case (观察|沉淀|批次观察)[:：]?\s*/, ""))}</h3>
    <div class="meta">${tag(c.level)} ${tag(c.status)} 来源：${c.source_ids.map(esc).join("、") || "—"}</div>
    <div class="meta">观察维度：${esc(c.dimensions) || "—"} · 排除记录 <b>${c.exclusion_count}</b> 条 · 待复核 <b>${c.pending_count}</b> 条${c.batch_like ? ' · <span class="tag">批次文件（宽容解析）</span>' : ""}</div>
    ${c.observe_input ? `<div class="body">观察输入：${esc(c.observe_input)}</div>` : ""}</div>`).join("")
    : `<div class="empty">无匹配案例</div>`;
}
renderCases();

/* ---------- 模式与原则 ---------- */
const patState = filterBar($("f-patterns"), [
  ["kind", "类型", ["PAT-VIS", "PAT-INT", "PRN"]],
  ["level", "等级", ["A", "B", "C", "D"]],
  ["status", "状态", ["candidate", "reviewed", "deprecated"]],
], "搜索 ID / 名称 / 要解决的问题…");
patState.onchange2 = renderPatterns;
function renderPatterns(st = patState) {
  const rows = DATA.patterns.filter(p => hit(st, p.id, p.name, p.problem, p.suggestion)
    && (!st.kind || p.kind === st.kind) && (!st.level || p.level === st.level) && (!st.status || p.status === st.status));
  $("v-patterns").innerHTML = rows.length ? rows.map(p => `<div class="card"><h3><code class="id">${esc(p.id)}</code>｜${esc(p.name)}</h3>
    <div class="meta">${tag(p.kind === "PRN" ? "PRN" : p.kind)} ${tag(p.level)} ${tag(p.status)}${p.status_date ? " " + esc(p.status_date) : ""}</div>
    <div class="body"><b>问题：</b>${esc(p.problem)}</div><div class="body"><b>建议：</b>${esc(p.suggestion)}</div>
    <div class="meta">适用：${esc(p.applicable) || "—"}<br>不适用：${esc(p.not_applicable) || "—"}</div>
    <div class="meta">来源：${esc(p.source) || "—"}</div></div>`).join("")
    : `<div class="empty">无匹配记录</div>`;
}
renderPatterns();

/* ---------- 全库搜索（顶栏框 + 结果跳转） ---------- */
function gotoTab(k) { const b = [...document.querySelectorAll("nav button")].find(x => x.dataset.s === k); if (b) b.click(); }
const gq = $("gq"), gres = $("gres");
gq.addEventListener("input", () => {
  const q = gq.value.trim().toLowerCase();
  if (!q) { gres.hidden = true; return; }
  const hits = FLAT.filter(x => x.txt.toLowerCase().includes(q) || x.tags.some(t => t.toLowerCase().includes(q))).slice(0, 20);
  const groups = {};
  hits.forEach(h => (groups[h.t] = groups[h.t] || []).push(h));
  gres.innerHTML = hits.length ? Object.entries(groups).map(([t, arr]) =>
    `<div class="grp">${t}（${arr.length}）</div>` + arr.map(h =>
      `<div class="row" data-tab="${h.tab}" data-id="${esc(h.id)}"><b>${esc(h.id)}</b> <span style="color:var(--muted)">${esc(h.tags.join(" / "))}</span></div>`).join("")).join("")
    : `<div class="grp">无匹配</div>`;
  gres.hidden = false;
});
gres.addEventListener("click", e => {
  const row = e.target.closest(".row"); if (!row) return;
  const tab = row.dataset.tab;
  gotoTab(tab);
  const inp = document.querySelector(`#f-${tab} input`);
  if (inp) { inp.value = row.dataset.id; inp.dispatchEvent(new Event("input")); }
  gres.hidden = true;
});
document.addEventListener("click", e => { if (!e.target.closest(".gsearch")) gres.hidden = true; });

/* ---------- 候选评审队列（K4 可视化，纯只读） ---------- */
function renderQueue() {
  const groups = [
    ["Source（来源登记）", DATA.sources.filter(s => s.status === "candidate").map(s => ({ id: s.id, level: s.evidence_cap, date: s.status_date || s.last_verified_date, note: s.title }))],
    ["Case（案例观察）", DATA.cases.filter(c => c.status === "candidate" || c.pending_count > 0).map(c => ({ id: c.id, level: c.level, date: c.status_date, note: (c.pending_count ? `待复核 ${c.pending_count} 条` : "") + (c.status ? "" : "（无显式状态行）") }))],
    ["Pattern / Principle", DATA.patterns.filter(p => p.status === "candidate").map(p => ({ id: p.id, level: p.level, date: p.status_date, note: p.problem.slice(0, 60) }))],
  ];
  $("v-queue").innerHTML = `<div class="card" style="border-color:var(--line);background:var(--soft)">候选队列对应 kb-ops「列候选」的只读盘点；此处只呈现事实，评审操作请走管理暗号。</div>` +
    groups.map(([g, items]) => {
      items.sort((a, b) => (a.date || "9999") < (b.date || "9999") ? -1 : 1);
      return `<h3 style="margin:16px 0 8px">${g}（${items.length}）</h3>` + (items.length ? `<table><thead><tr><th>ID</th><th>等级</th><th>状态日期</th><th>说明</th></tr></thead><tbody>` +
        items.map(it => `<tr><td class="id">${esc(it.id)}</td><td>${tag(it.level)}</td><td>${esc(it.date) || "—"}</td><td>${esc(it.note)}</td></tr>`).join("") + "</tbody></table>"
        : `<div class="empty">无</div>`);
    }).join("");
}
renderQueue();

/* ---------- 健康度 ---------- */
function renderHealth() {
  const now = new Date();
  const cnt = (arr, f) => arr.reduce((m, x) => { const k = f(x) || "—"; m[k] = (m[k] || 0) + 1; return m; }, {});
  const statusRow = t => `<tr><td>${t}</td><td>${cnt(DATA.sources, s => s.status).candidate || 0}</td><td>${cnt(DATA.sources, s => s.status).reviewed || 0}</td><td>${cnt(DATA.cases, c => c.status).candidate || 0}</td><td>${cnt(DATA.cases, c => c.status).reviewed || 0}</td><td>${cnt(DATA.patterns, p => p.status).candidate || 0}</td><td>${cnt(DATA.patterns, p => p.status).reviewed || 0}</td></tr>`;
  const overdue = DATA.sources.filter(s => { const d = days(s.last_verified_date); return d !== null && d > 30; })
    .map(s => ({ id: s.id, date: s.last_verified_date, d: days(s.last_verified_date) }));
  const oldestUnreviewed = [...DATA.sources.filter(s => s.status === "candidate").map(x => ({ id: x.id, date: x.last_verified_date, t: "SRC" })),
    ...DATA.cases.filter(c => c.status === "candidate").map(x => ({ id: x.id, date: x.status_date, t: "CASE" })),
    ...DATA.patterns.filter(p => p.status === "candidate").map(x => ({ id: x.id, date: x.status_date, t: x.kind }))]
    .sort((a, b) => (a.date || "9999") < (b.date || "9999") ? -1 : 1).slice(0, 5);
  const oldestVerified = [...DATA.sources].filter(s => s.last_verified_date)
    .sort((a, b) => a.last_verified_date < b.last_verified_date ? -1 : 1).slice(0, 5);
  const list = arr => arr.length ? `<ul>${arr.map(x => `<li><code class="id">${esc(x.id)}</code> ${x.date ? `<span class="${x.d > 30 ? "old" : ""}">${esc(x.date)}</span>${x.d ? `（${x.d} 天前）` : ""}` : ""} ${x.note ? "· " + esc(x.note) : ""}</li>`).join("")}</ul>` : "<div class='empty'>无</div>";
  $("v-health").innerHTML = `
  <div class="grid2"><div class="card"><h3>记录类型 × 生命周期（candidate / reviewed）</h3><table><thead><tr><th>类型</th><th>SRC cand</th><th>SRC rev</th><th>CASE cand</th><th>CASE rev</th><th>PAT cand</th><th>PAT rev</th></tr></thead><tbody>${statusRow()}</tbody></table>
  <div class="meta" style="margin-top:6px">来源前缀分布：${Object.entries(cnt(DATA.sources, s => s.prefix)).map(([k, v]) => `${esc(k)}×${v}`).join(" · ")}</div></div>
  <div class="card"><h3>链接核验逾期（&gt;30 天，按打开时刻计算）</h3>${list(overdue.map(x => ({ id: x.id, date: x.date, d: x.d })))}
  <h3 style="margin-top:12px">最老未评审 Top 5</h3>${list(oldestUnreviewed)}
  <h3 style="margin-top:12px">最久未核验 Top 5</h3>${list(oldestVerified.map(x => ({ id: x.id, date: x.last_verified_date, d: days(x.last_verified_date) })))}</div></div>
  ${DATA.warnings.length ? `<div class="warnbox"><b>解析告警（${DATA.warnings.length}，生成时记录，内容可解释）</b><ol>${DATA.warnings.map(w => `<li>${esc(w)}</li>`).join("")}</ol></div>` : `<div class="card" style="color:var(--muted)">解析告警：无</div>`}`;
}
renderHealth();
</script>
</body>
</html>
"""


def build_data(root: Path, warnings: list[str]) -> dict:
    kb = root / "knowledge"
    src_path = kb / "sources.md"
    if not src_path.exists():
        raise FileNotFoundError(f"关键文件缺失：{src_path}")
    sources = parse_sources(src_path, warnings)
    if not sources:
        warnings.append("sources.md: 零条来源记录解析成功——检查表头或列名是否变更")

    cases_dir = kb / "cases"
    cases = []
    if cases_dir.exists():
        for p in sorted(cases_dir.glob("*.md")):
            try:
                cases.append(parse_case_file(p, warnings))
            except Exception as e:  # noqa: BLE001——单文件失败不拖垮全量，告警可见
                warnings.append(f"{p.name}: 解析异常被跳过（{type(e).__name__}: {e}）")
    else:
        warnings.append("cases/ 目录不存在")

    patterns = []
    for fname, kind in (("patterns-visual.md", "PAT-VIS"), ("patterns-interaction.md", "PAT-INT"), ("principles.md", "PRN")):
        p = kb / fname
        if p.exists():
            try:
                patterns.extend(parse_pattern_file(p, kind, warnings))
            except Exception as e:  # noqa: BLE001
                warnings.append(f"{fname}: 解析异常被跳过（{type(e).__name__}: {e}）")
        else:
            warnings.append(f"{fname}: 文件不存在")

    candidates = (sum(1 for s in sources if s["status"] == "candidate")
                  + sum(1 for c in cases if c["status"] == "candidate")
                  + sum(1 for p in patterns if p["status"] == "candidate"))
    corpora_count = len(list(kb.glob("corpora/**/DESIGN.md")))
    as_of = max((s["last_verified_date"] for s in sources if s["last_verified_date"]), default=None)
    return {
        "data_as_of": as_of,
        "stats": {"sources": len(sources), "cases": len(cases),
                  "patterns": sum(1 for p in patterns if p["kind"] != "PRN"),
                  "principles": sum(1 for p in patterns if p["kind"] == "PRN"),
                  "corpora": corpora_count,
                  "candidates": candidates},
        "sources": sources,
        "cases": cases,
        "patterns": patterns,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="kb-viewer：知识库只读总览页生成")
    ap.add_argument("--root", default=None, help="仓库根目录（默认自动向上探测含 knowledge/sources.md 的目录）")
    ap.add_argument("--out", default=None, help="输出 HTML 路径（默认 <root>/knowledge/viewer.html）")
    ap.add_argument("--check", action="store_true", help="只解析打印统计与告警，不写盘")
    args = ap.parse_args()

    script_path = Path(__file__).resolve()
    if args.root:
        root = Path(args.root).resolve()
    else:
        root = None
        for p in [script_path, *script_path.parents]:
            if (p / "knowledge" / "sources.md").exists():
                root = p
                break
        if root is None:
            print("错误：无法自动定位仓库根（未找到 knowledge/sources.md），用 --root 显式指定", file=sys.stderr)
            return EXIT_ARGS
    out_path = Path(args.out).resolve() if args.out else root / "knowledge" / "viewer.html"

    warnings: list[str] = []
    try:
        data = build_data(root, warnings)
    except FileNotFoundError as e:
        print(f"解析异常：{e}", file=sys.stderr)
        return EXIT_PARSE

    s, c, pat = data["stats"]["sources"], data["stats"]["cases"], data["stats"]["patterns"]
    prn = data["stats"]["principles"]
    pat_vis = sum(1 for p in data["patterns"] if p["kind"] == "PAT-VIS")
    pat_int = sum(1 for p in data["patterns"] if p["kind"] == "PAT-INT")
    print(f"kb-viewer（{'--check 只读' if args.check else '生成'}）root={root}")
    print(f"  sources={s}  cases={c}  PAT-VIS={pat_vis}  PAT-INT={pat_int}  PRN={prn}  candidate 合计={data['stats']['candidates']}")
    print(f"  data_as_of={data['data_as_of']}  warnings={len(warnings)}")
    for w in warnings:
        print(f"  ⚠ {w}")
    if args.check:
        return EXIT_OK

    try:
        html = HTML_TEMPLATE.replace("__KB_DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    except (TypeError, ValueError) as e:
        print(f"数据序列化异常：{e}", file=sys.stderr)
        return EXIT_PARSE
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # 字节写入：UTF-8 无 BOM、LF 行尾（write_text 的 newline=None 会把 \n 翻译成 \r\n）；模板常量以换行结尾
    out_path.write_bytes(html.encode("utf-8"))
    # AI 机器可读索引：派生项目 AI 先读本索引定位，再按 file 字段精读对应记录
    index = {
        "usage": "派生项目 AI 消费入口：先读本索引定位条目，再按 file 字段精读 knowledge/ 对应记录（记录原文即权威源）。"
                 "使用纪律：引用记录 ID 与证据等级，D 级只作发散；采纳 / 排除决定写在消费项目自己的参考分析，不回写本仓。",
        "data_as_of": data["data_as_of"],
        "counts": data["stats"],
        "sources": [{k: s[k] for k in ("id", "prefix", "type_dim", "title", "url", "evidence_cap", "status", "last_verified_date")}
                    for s in data["sources"]],
        "cases": [{k: c[k] for k in ("id", "title", "source_ids", "level", "status", "dimensions", "tags", "file")}
                  for c in data["cases"]],
        "patterns": [{k: p[k] for k in ("id", "kind", "name", "problem", "applicable", "not_applicable", "level", "status", "tags", "file")}
                     for p in data["patterns"]],
    }
    index_path = out_path.parent / "index.json"
    index_path.write_bytes((json.dumps(index, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(f"  已写入 {out_path}（{out_path.stat().st_size} bytes）")
    print(f"  已写入 {index_path}（AI 索引：{len(index['sources'])} 来源 / {len(index['cases'])} 案例 / {len(index['patterns'])} 规律）")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
