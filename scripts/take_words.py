"""按游标取当日 80 词并立即写回进度文件（含 history 快照）。"""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(r"D:\01沉安\01 AI时代的基础知识图谱学习\英语")
MEM = ROOT / ".workbuddy" / "memory"
PROGRESS = MEM / "长文任务进度.json"
CORPUS = MEM / "词库-全部.json"
OUT = MEM / "wecom-out" / "today_words.json"


def main():
    date_str = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
    issue = int(sys.argv[2]) if len(sys.argv) > 2 else None
    p = json.loads(PROGRESS.read_text(encoding="utf-8"))
    c = json.loads(CORPUS.read_text(encoding="utf-8"))
    if "未学习" not in p or "复习" not in p or "history" not in p:
        p = {"未学习": {"cursor": 0, "total": 2493, "round": 1},
             "复习": {"cursor": 0, "total": 1773, "round": 1}, "history": []}
    if issue is None:
        issue = len(p["history"]) + 1

    taken = {}
    snapshot = {"date": date_str, "issue": issue}
    for key, size in (("未学习", 40), ("复习", 40)):
        st = p[key]
        bank = c[key]
        assert st["total"] == len(bank), (key, st["total"], len(bank))
        start = st["cursor"]
        end = start + size
        if end > st["total"]:
            st["cursor"] = end - st["total"]
            st["round"] += 1
        else:
            st["cursor"] = end
        # 按编号切片，包含回卷情形
        nums = list(range(start + 1, min(start + size, st["total"]) + 1))
        if len(nums) < size:
            nums += list(range(1, size - len(nums) + 1))
        items = [bank[n - 1] for n in nums]
        assert all(it["n"] == n for it, n in zip(items, nums))
        taken[key] = items
        snapshot[key] = {"from": nums[0], "to": nums[-1],
                         "words": ", ".join(it["w"] for it in items)}
    snapshot["round"] = 1
    p["history"].append(snapshot)
    PROGRESS.write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"date": date_str, "issue": issue, "taken": taken},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print("issue", issue, "未学习", snapshot["未学习"]["from"], "-", snapshot["未学习"]["to"],
          "复习", snapshot["复习"]["from"], "-", snapshot["复习"]["to"])
    print("new cursors:", p["未学习"], p["复习"])
    print("history:", len(p["history"]))
    for key in ("未学习", "复习"):
        print(key, ": ", " ".join(f"{it['w']}({it['n']})" for it in taken[key]))


if __name__ == "__main__":
    main()
