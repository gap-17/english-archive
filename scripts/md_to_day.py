#!/usr/bin/env python3
"""把已有 Markdown 讲义转换为站点 HTML 每日页面（存量迁移工具）。

用法：
    python scripts/md_to_day.py "../每日长文/每日长文-2026-12-12-第9期.md"

后续内容请直接按 templates/day-template.html 产出 HTML，不再生成 Markdown。
"""
import datetime
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, "templates", "day-template.html")
DAYS = os.path.join(ROOT, "days")


def inline(text):
    text = html.escape(text, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def split_blocks(part):
    return [b for b in re.split(r"\n\s*\n", part.strip()) if b.strip()]


def render_sentences(part):
    out = []
    for block in split_blocks(part):
        lines = block.splitlines()
        en_lines, zh_lines, note_lines = [], [], []
        for line in lines:
            s = line.strip()
            if not s:
                continue
            if line.startswith("\u3000"):
                (note_lines if s.startswith("〔注") else zh_lines).append(s.lstrip("\u3000"))
            else:
                en_lines.append(s)
        en = " ".join(en_lines).strip()
        tag = ""
        m = re.match(r"^(\[L\d+\])\s*(.*)$", en)
        if m:
            tag, en = m.group(1), m.group(2)
        tag_html = f'<span class="tag">{html.escape(tag)}</span>' if tag else ""
        out.append('<div class="entry">')
        out.append(f'<div class="en">{tag_html}{inline(en)}</div>')
        if zh_lines:
            out.append(f'<div class="zh">{inline(" ".join(zh_lines))}</div>')
        if note_lines:
            out.append(f'<div class="note">{inline(" ".join(note_lines))}</div>')
        out.append("</div>")
    return "\n".join(out)


def render_breakdown(part):
    out = []
    for block in split_blocks(part):
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        title = lines[0].strip("*").strip()
        out.append('<div class="breakdown">')
        out.append(f"<h3>{inline(title)}</h3>")
        for line in lines[1:]:
            if line.startswith("- "):
                item = line[2:]
                m = re.match(r"^([^：]+)：(.*)$", item)
                if m:
                    out.append(f'<p><span class="label">{inline(m.group(1))}：</span>{inline(m.group(2))}</p>')
                else:
                    out.append(f"<p>{inline(item)}</p>")
        out.append("</div>")
    return "\n".join(out)


def render_table(part):
    rows = [l.strip() for l in part.splitlines() if l.strip().startswith("|")]
    if len(rows) < 2:
        return "<p>（暂无内容）</p>"
    def cells(row):
        return [c.strip() for c in row.strip().strip("|").split("|")]
    head = cells(rows[0])
    body = rows[2:]
    out = ["<table>", "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>", "<tbody>"]
    for row in body:
        cols = cells(row)
        for i, c in enumerate(cols):
            cls = ""
            if c == "是":
                cls = ' class="yes"'
            elif c == "否":
                cls = ' class="no"'
            cols[i] = f'<td{cls}>{inline(c)}</td>'
        out.append("<tr>" + "".join(cols) + "</tr>")
    out += ["</tbody>", "</table>"]
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print("用法: python scripts/md_to_day.py <markdown文件路径>")
        sys.exit(2)
    src = os.path.abspath(sys.argv[1])
    text = open(src, encoding="utf-8").read()
    title = re.search(r"^#\s*每日长文精读\s*·\s*(\d{4}-\d{2}-\d{2})（第\s*(\d+)\s*期）", text, re.M)
    if not title:
        raise SystemExit("无法解析标题中的日期与期号")
    date, issue = title.group(1), title.group(2)
    sub = re.search(r"^>\s*今日主题：(.*?)\｜\s*(.*)$", text, re.M)
    topic = sub.group(1).strip() if sub else "未命名主题"
    counts = sub.group(2).strip() if sub else ""

    sections = {}
    for key, next_key in [
        ("一、英文原文（逐句对照）", "二、长难句拆解"),
        ("二、长难句拆解", "三、词汇卡片"),
        ("三、词汇卡片", "四、今日 80 词总表"),
        ("四、今日 80 词总表", None),
    ]:
        pat = re.escape("## " + key) + r"(.*?)(?=" + (re.escape("## " + next_key) if next_key else r"\Z") + r")"
        m = re.search(pat, text, re.S)
        sections[key] = m.group(1) if m else ""

    tpl = open(TPL, encoding="utf-8").read()
    # 模板顶部的说明注释里也出现了 {{...}} 字样，先移除，避免被占位符替换重复注入内容
    tpl = re.sub(r"<!--.*?-->\s*", "", tpl, count=1, flags=re.S)
    week = datetime.date.fromisoformat(date).isocalendar()
    week_link = f"../weeks/{week.year}-W{week.week:02d}.html"

    others = sorted(p for p in os.listdir(DAYS) if p.endswith(".html") and p != date + ".html")
    prev_link = next_link = ""
    if others:
        before = [p for p in others if p < date + ".html"]
        after = [p for p in others if p > date + ".html"]
        if before:
            p = before[-1][:-5]
            prev_link = f'<a href="{p}.html">← 上一期（{p}）</a>'
        if after:
            p = after[0][:-5]
            next_link = f'<a href="{p}.html">下一期（{p}）→</a>'

    out = (tpl.replace("{{DATE}}", date)
              .replace("{{ISSUE}}", issue)
              .replace("{{TOPIC}}", html.escape(topic, quote=False))
              .replace("{{COUNTS}}", html.escape(counts, quote=False))
              .replace("{{SENTENCES}}", render_sentences(sections["一、英文原文（逐句对照）"]))
              .replace("{{BREAKDOWN}}", render_breakdown(sections["二、长难句拆解"]))
              .replace("{{VOCAB_CARDS}}", render_table(sections["三、词汇卡片"]))
              .replace("{{WORD_TABLE}}", render_table(sections["四、今日 80 词总表"]))
              .replace("{{WEEK_LINK}}", week_link)
              .replace("{{PREV_LINK}}", prev_link)
              .replace("{{NEXT_LINK}}", next_link))

    os.makedirs(DAYS, exist_ok=True)
    dest = os.path.join(DAYS, date + ".html")
    open(dest, "w", encoding="utf-8").write(out)
    print("生成:", dest, f"({len(out.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
