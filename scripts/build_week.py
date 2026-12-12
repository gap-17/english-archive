#!/usr/bin/env python3
"""每周整合：扫描每日 HTML 页面 -> 生成周汇总页 -> 重建首页索引。

用法：
    python scripts/build_week.py                 # 基于系统当前日期，整合最近 7 天
    python scripts/build_week.py --days 14       # 整合最近 14 天
    python scripts/build_week.py --all           # 整合全部已有页面
    python scripts/build_week.py --week 2026-W51 # 只整合指定 ISO 周

脚本处理 days/YYYY-MM-DD.html 及 days/YYYY-MM-DD-第N期.html，不依赖 Markdown。
"""
import argparse
import datetime
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAYS = os.path.join(ROOT, "days")
WEEKS = os.path.join(ROOT, "weeks")
INDEX = os.path.join(ROOT, "index.html")
EXAMS = os.path.join(ROOT, "exam")
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:-第\d+期)?\.html$")


def iso_week(date_str):
    y, w, _ = datetime.date.fromisoformat(date_str).isocalendar()
    return f"{y}-W{w:02d}"


def parse_day(path, date, name):
    text = open(path, encoding="utf-8").read()
    title = re.search(r"<h1>(.*?)</h1>", text, re.S)
    title = html.unescape(re.sub(r"<.*?>", "", title.group(1))).strip() if title else f"每日长文精读 · {date}"
    meta = re.search(r'<p class="meta">(.*?)</p>', text, re.S)
    meta_text = html.unescape(re.sub(r"<.*?>", "", meta.group(1))).strip() if meta else ""
    topic = ""
    m = re.search(r"今日主题：(.*?)\s*[｜|]", meta_text)
    if m:
        topic = m.group(1).strip()
    counts = ""
    m = re.search(r"取词：(.*?)\s*[｜|]\s*(.*)$", meta_text)
    if m:
        counts = f"取词：{m.group(1).strip()} ｜ {m.group(2).strip()}"
    return {"date": date, "title": title, "topic": topic, "counts": counts,
            "week": iso_week(date), "file": name, "href": f"../days/{name}"}


def collect_days():
    items = []
    for name in os.listdir(DAYS):
        m = DATE_RE.match(name)
        if m:
            items.append(parse_day(os.path.join(DAYS, name), m.group(1), name))
    return sorted(items, key=lambda x: (x["date"], x["file"]))


def collect_exams():
    """扫描真题精读页，供首页索引使用。"""
    items = []
    if not os.path.isdir(EXAMS):
        return items
    for name in sorted(os.listdir(EXAMS), reverse=True):
        if not name.endswith(".html"):
            continue
        text = open(os.path.join(EXAMS, name), encoding="utf-8").read()
        title = re.search(r"<h1>(.*?)</h1>", text, re.S)
        title = html.unescape(re.sub(r"<.*?>", "", title.group(1))).strip() if title else name[:-5]
        meta = re.search(r'<(?:p|div) class="exam-meta">(.*?)</(?:p|div)>', text, re.S)
        meta_text = html.unescape(re.sub(r"<.*?>", " ", meta.group(1))).strip() if meta else ""
        meta_text = re.sub(r"\s+", " ", meta_text)
        items.append({"title": title, "meta": meta_text, "file": name})
    return items


def render_week(week, items):
    heading = f"{week[:4]} 年第 {int(week[-2:])} 周汇总"
    lines = [
        "<!DOCTYPE html>", '<html lang="zh-CN">', "<head>", '  <meta charset="utf-8">',
        '  <meta name="viewport" content="width=device-width, initial-scale=1">',
        f"  <title>{html.escape(heading)}</title>",
        '  <link rel="stylesheet" href="../assets/style.css">',
        '  <script src="../assets/app.js" defer></script>', "</head>", "<body>",
        '<header class="site-header"><div class="inner">',
        '  <p class="site-title"><a href="../index.html">考研英语长文精读 · 归档站</a></p>',
        '  <nav class="site-nav"><a href="../index.html">首页</a><a href="../about.html">使用说明</a></nav>',
        "</div></header>", "<main>",
        f"  <h1>{html.escape(heading)}</h1>",
        f'  <p class="meta">本周收录 {len(items)} 篇每日讲义，覆盖 {items[0]["date"]} 至 {items[-1]["date"]}。</p>',
        "  <h2>本周每日页面</h2>",
    ]
    for it in items:
        lines += [
            '  <div class="card">',
            f'    <h3><a href="{it["href"]}">{html.escape(it["title"])}</a></h3>',
            f'    <div class="meta">主题：{html.escape(it["topic"])} ｜ {html.escape(it["counts"])}</div>',
            "  </div>",
        ]
    lines += ["</main>",
              '<footer class="site-footer">每周整合页 · 由 scripts/build_week.py 自动生成</footer>',
              "</body>", "</html>"]
    return "\n".join(lines)


def replace_block(text, start_marker, end_marker, body):
    pattern = re.escape(start_marker) + r".*?" + re.escape(end_marker)
    replacement = start_marker + "\n" + body + "\n    " + end_marker
    new, n = re.subn(pattern, lambda _: replacement, text, count=1, flags=re.S)
    if n == 0:
        raise SystemExit(f"索引中未找到区块 {start_marker} / {end_marker}")
    return new


def rebuild_index(all_days, all_weeks, exams):
    text = open(INDEX, encoding="utf-8").read()
    recent = sorted(all_days, key=lambda x: x["date"], reverse=True)[:7]
    day_cards = "\n".join(
        '    <div class="card">\n'
        f'      <h3><a href="days/{d["file"]}">{html.escape(d["title"])}</a></h3>\n'
        f'      <div class="meta">主题：{html.escape(d["topic"])} ｜ {html.escape(d["counts"])}</div>\n'
        "    </div>"
        for d in recent
    ) or '    <div class="card">暂无每日页面</div>'
    week_cards = "\n".join(
        '    <div class="card">\n'
        f'      <h3><a href="weeks/{w}.html">{w[:4]} 年第 {int(w[-2:])} 周汇总</a></h3>\n'
        f'      <div class="meta">收录 {n} 篇每日讲义。</div>\n'
        "    </div>"
        for w, n in sorted(all_weeks.items(), reverse=True)
    ) or '    <div class="card">暂无周汇总</div>'
    exam_cards = "\n".join(
        '    <div class="card">\n'
        f'      <h3><a href="exam/{e["file"]}">{html.escape(e["title"])}</a></h3>\n'
        f'      <div class="meta">{html.escape(e["meta"])}</div>\n'
        "    </div>"
        for e in exams
    ) or '    <div class="card">暂无真题精读页面</div>'
    text = replace_block(text, "<!-- DAYS_START -->", "<!-- DAYS_END -->", day_cards)
    text = replace_block(text, "<!-- EXAMS_START -->", "<!-- EXAMS_END -->", exam_cards)
    text = replace_block(text, "<!-- WEEKS_START -->", "<!-- WEEKS_END -->", week_cards)
    open(INDEX, "w", encoding="utf-8").write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7, help="整合最近 N 天（默认 7）")
    ap.add_argument("--all", action="store_true", help="整合全部已有页面")
    ap.add_argument("--week", help="只整合指定 ISO 周，如 2026-W51")
    args = ap.parse_args()

    os.makedirs(WEEKS, exist_ok=True)
    all_days = collect_days()
    if not all_days:
        raise SystemExit("days/ 下没有可整合的每日 HTML 页面")

    if args.week:
        selected = [d for d in all_days if d["week"] == args.week]
        if not selected:
            raise SystemExit(f"没有属于 {args.week} 的每日页面")
    elif args.all:
        selected = all_days
    else:
        cutoff = (datetime.date.today() - datetime.timedelta(days=args.days - 1)).isoformat()
        selected = [d for d in all_days if d["date"] >= cutoff]

    by_week = {}
    for d in selected:
        by_week.setdefault(d["week"], []).append(d)

    for week, items in by_week.items():
        dest = os.path.join(WEEKS, week + ".html")
        open(dest, "w", encoding="utf-8").write(render_week(week, items))
        print(f"周汇总: {dest}（{len(items)} 篇）")

    week_counts = {}
    for d in all_days:
        week_counts[d["week"]] = week_counts.get(d["week"], 0) + 1
    for name in os.listdir(WEEKS):
        if name.endswith(".html") and name[:-5] not in week_counts:
            week_counts[name[:-5]] = 0
    exams = collect_exams()
    rebuild_index(all_days, week_counts, exams)
    print(f"索引已更新: {INDEX}（{len(all_days)} 个每日页，{len(exams)} 篇真题精读，{len(week_counts)} 个周汇总）")


if __name__ == "__main__":
    main()
