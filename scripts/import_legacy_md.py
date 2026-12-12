#!/usr/bin/env python3
"""批量把历史 Markdown 讲义迁移为站点 HTML 每日页面。

兼容两代历史格式：
  - 第 1-8 期：中文译文/注释以 '>' 引用开头，长难句标签写作 **[L1]**
  - 第 9 期起：中文译文/注释以全角空格开头，标签写作 [L1]

用法：
    python scripts/import_legacy_md.py

只读取 每日长文/每日长文-*.md，输出到 days/*.html，不生成 Markdown。
"""
import datetime
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAYS = os.path.join(ROOT, "days")
MD_DIR = os.path.abspath(os.path.join(ROOT, "..", "每日长文"))
TPL = os.path.join(ROOT, "templates", "day-template.html")


def inline(text):
    text = html.escape(text, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def split_blocks(part):
    return [b for b in re.split(r"\n\s*\n", part.strip())
            if b.strip() and b.strip() != "---"]


def classify(line):
    """返回 (kind, text)：en / zh / note / skip"""
    s = line.strip()
    if not s or s == "---":
        return "skip", ""
    if s.startswith(">"):
        t = s.lstrip(">").strip()
        return ("note" if t.startswith("〔注") else "zh"), t
    if line.startswith("\u3000"):
        t = s.lstrip("\u3000")
        return ("note" if t.startswith("〔注") else "zh"), t
    if s.startswith("（全文") or s.startswith("(全文"):
        return "skip", ""
    return "en", s


def render_sentences(part):
    out = []
    for block in split_blocks(part):
        en, zh, note = [], [], []
        for line in block.splitlines():
            kind, text = classify(line)
            if kind == "en":
                en.append(text)
            elif kind == "zh":
                zh.append(text)
            elif kind == "note":
                note.append(text)
        if not en:
            continue
        sentence = " ".join(en).strip()
        sentence = re.sub(r"^\*\*(\[L\d+\])\*\*\s*", r"\1 ", sentence)
        m = re.match(r"^(\[L\d+\])\s*(.*)$", sentence)
        tag = ""
        if m:
            tag, sentence = m.group(1), m.group(2)
        tag_html = f'<span class="tag">{html.escape(tag)}</span>' if tag else ""
        out.append('<div class="entry">')
        out.append(f'<div class="en">{tag_html}{inline(sentence)}</div>')
        if zh:
            out.append(f'<div class="zh">{inline(" ".join(zh))}</div>')
        if note:
            out.append(f'<div class="note">{inline(" ".join(note))}</div>')
        out.append("</div>")
    return "\n".join(out)


def render_breakdown(part):
    out = []
    for block in split_blocks(part):
        lines = [l.strip() for l in block.splitlines()
                 if l.strip() and l.strip() != "---"]
        if not lines:
            continue
        out.append('<div class="breakdown">')
        out.append(f"<h3>{inline(lines[0])}</h3>")
        for line in lines[1:]:
            if not line.startswith("- "):
                continue
            item = line[2:]
            m = re.match(r"^\*\*(.+?)\*\*：\s*(.*)$", item)
            if not m:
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

    head, body = cells(rows[0]), rows[2:]
    out = ["<table>", "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>", "<tbody>"]
    for row in body:
        cols = cells(row)
        for i, c in enumerate(cols):
            cls = ' class="yes"' if c == "是" else (' class="no"' if c == "否" else "")
            cols[i] = f"<td{cls}>{inline(c)}</td>"
        out.append("<tr>" + "".join(cols) + "</tr>")
    out += ["</tbody>", "</table>"]
    return "\n".join(out)


def parse_meta(text):
    title = re.search(r"^#\s*每日长文精读\s*·\s*(\d{4}-\d{2}-\d{2})（第\s*(\d+)\s*期）", text, re.M)
    if not title:
        return None
    date, issue = title.group(1), title.group(2)
    sub = re.search(r"^\s*>\s*今日主题：(.*?)\s*[｜|]\s*(.*)$", text, re.M)
    topic = sub.group(1).strip() if sub else "未命名主题"
    counts = sub.group(2).strip() if sub else ""
    return date, issue, topic, counts


def get_sections(text):
    pairs = [
        ("一、英文原文（逐句对照）", "二、长难句拆解"),
        ("二、长难句拆解", "三、词汇卡片"),
        ("三、词汇卡片", "四、今日 80 词总表"),
        ("四、今日 80 词总表", None),
    ]
    result = {}
    for key, nxt in pairs:
        pat = re.escape("## " + key) + r"(.*?)(?=" + (re.escape("## " + nxt) if nxt else r"\Z") + r")"
        m = re.search(pat, text, re.S)
        result[key] = m.group(1) if m else ""
    return result


def plan_names(md_files):
    """决定输出文件名：同日多期时，默认期号用 YYYY-MM-DD.html，其余带 -第N期 后缀。"""
    by_date = {}
    for path in md_files:
        meta = parse_meta(open(path, encoding="utf-8").read())
        if not meta:
            print("跳过（标题无法解析）:", path)
            continue
        date, issue = meta[0], int(meta[1])
        by_date.setdefault(date, []).append((issue, path))

    plan = []
    for date, items in sorted(by_date.items()):
        items.sort()
        standard = os.path.join(DAYS, date + ".html")
        standard_issue = None
        if os.path.exists(standard):
            head = open(standard, encoding="utf-8").read(3000)
            m = re.search(r"第\s*(\d+)\s*期", head)
            standard_issue = int(m.group(1)) if m else None
        for issue, path in items:
            default_issue = standard_issue if standard_issue is not None else items[0][0]
            name = date + ".html" if (len(items) == 1 or issue == default_issue) else f"{date}-第{issue}期.html"
            plan.append((date, issue, path, name))
    return plan


def main():
    md_files = sorted(
        os.path.join(MD_DIR, n) for n in os.listdir(MD_DIR)
        if n.startswith("每日长文-") and n.endswith(".md")
    )
    plan = plan_names(md_files)
    existing = [n for n in os.listdir(DAYS) if n.endswith(".html")]
    issue_by_name = {p[3]: p[1] for p in plan}

    def page_key(name):
        m = re.match(r"^(\d{4}-\d{2}-\d{2})", name)
        date = m.group(1) if m else name
        m = re.search(r"第(\d+)期", name)
        if m:
            issue = int(m.group(1))
        elif name in issue_by_name:
            issue = issue_by_name[name]
        else:
            head = open(os.path.join(DAYS, name), encoding="utf-8").read(3000)
            m = re.search(r"第\s*(\d+)\s*期", head)
            issue = int(m.group(1)) if m else 0
        return date, issue

    all_names = sorted(set(existing) | set(issue_by_name), key=page_key)
    tpl = re.sub(r"<!--.*?-->\s*", "", open(TPL, encoding="utf-8").read(), count=1, flags=re.S)

    for date, issue, path, name in plan:
        text = open(path, encoding="utf-8").read()
        _, _, topic, counts = parse_meta(text)
        sec = get_sections(text)
        week = datetime.date.fromisoformat(date).isocalendar()
        week_link = f"../weeks/{week.year}-W{week.week:02d}.html"
        idx = all_names.index(name)
        prev_link = f'<a href="{all_names[idx - 1]}">← 上一期（{all_names[idx - 1][:-5]}）</a>' if idx > 0 else ""
        next_link = f'<a href="{all_names[idx + 1]}">下一期（{all_names[idx + 1][:-5]}）→</a>' if idx < len(all_names) - 1 else ""
        out = (tpl.replace("{{DATE}}", date)
                  .replace("{{ISSUE}}", str(issue))
                  .replace("{{TOPIC}}", html.escape(topic, quote=False))
                  .replace("{{COUNTS}}", html.escape(counts, quote=False))
                  .replace("{{SENTENCES}}", render_sentences(sec["一、英文原文（逐句对照）"]))
                  .replace("{{BREAKDOWN}}", render_breakdown(sec["二、长难句拆解"]))
                  .replace("{{VOCAB_CARDS}}", render_table(sec["三、词汇卡片"]))
                  .replace("{{WORD_TABLE}}", render_table(sec["四、今日 80 词总表"]))
                  .replace("{{WEEK_LINK}}", week_link)
                  .replace("{{PREV_LINK}}", prev_link)
                  .replace("{{NEXT_LINK}}", next_link))
        open(os.path.join(DAYS, name), "w", encoding="utf-8").write(out)
        print(f"生成: {os.path.join(DAYS, name)} ({len(out.encode('utf-8'))} bytes)")

    # 统一校正全部页面的上一期/下一期链接（包括直接产出 HTML 的第 10 期）
    nav_re = re.compile(r'(<p class="meta">\s*)(?:<a [^>]*>[^<]*</a>\s*)*(</p>)')
    for name in all_names:
        path = os.path.join(DAYS, name)
        text = open(path, encoding="utf-8").read()
        idx = all_names.index(name)
        prev_link = f'<a href="{all_names[idx - 1]}">← 上一期（{all_names[idx - 1][:-5]}）</a>' if idx > 0 else ""
        next_link = f'<a href="{all_names[idx + 1]}">下一期（{all_names[idx + 1][:-5]}）→</a>' if idx < len(all_names) - 1 else ""
        new_text, n = nav_re.subn(lambda m: m.group(1) + prev_link + " " + next_link + "\n    " + m.group(2), text, count=1)
        if n:
            open(path, "w", encoding="utf-8").write(new_text)
    print(f"导航链接已统一校正：{len(all_names)} 个页面")


if __name__ == "__main__":
    main()
