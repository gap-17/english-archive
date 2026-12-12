#!/usr/bin/env python3
"""通过本地 GitHub 服务（gh CLI + git）把静态站点部署到指定仓库。

用法：
    python scripts/deploy.py --dry-run     # 校验配置、打印将执行的命令，不推送
    python scripts/deploy.py               # 真正部署（需先填好 config.json 占位项）

凭据优先使用本机 gh CLI 已登录的 keyring（当前账号 gap-17）。
若改用 token，可在 config.json 的 credentials.env_token 指定环境变量名。
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "config.json")
SITE = ROOT
IGNORE = {".git", "__pycache__", ".DS_Store"}


def run(cmd, cwd=None):
    print("  $", " ".join(cmd))
    if "--dry-run" in sys.argv:
        return
    subprocess.run(cmd, cwd=cwd, check=True)


def load_config():
    cfg = json.load(open(CONFIG, encoding="utf-8"))
    return cfg


def placeholders(cfg):
    found = []
    def walk(obj, path=""):
        if isinstance(obj, dict):
            for k, v in obj.items():
                walk(v, f"{path}.{k}" if path else k)
        elif isinstance(obj, str) and ("REPLACE_" in obj):
            found.append(f"{path} = {obj}")
    walk(cfg)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="只校验并打印命令")
    args = ap.parse_args()

    cfg = load_config()
    repo = cfg["repository"]
    branch = repo["branch"]
    owner, name = repo["owner"], repo["name"]

    print(f"站点目录: {SITE}")
    print(f"目标仓库: {owner}/{name}  分支: {branch}")
    print(f"凭据来源: {cfg['credentials']['source']} ({cfg['credentials']['credential_path']})")

    ph = placeholders(cfg)
    if ph:
        print("\n检测到占位配置，尚未指定真实仓库/分支/凭据位置：")
        for line in ph:
            print("  -", line)
        print("\n部署预案（填入真实值后执行 python scripts/deploy.py 即会推送）：")
        print("  1) gh auth status && gh auth setup-git")
        print(f"  2) git clone {repo['remote_url']} <临时目录>")
        print("  3) 同步 site/ 内容到临时目录")
        print(f"  4) git checkout -B {branch} && git add -A && git commit -m 'site: update archive'")
        print(f"  5) git push origin {branch}")
        if not args.dry_run:
            print("\n未执行推送：请先把 config.json 中的 REPLACE_* 替换为真实值。")
            sys.exit(0)
        return

    if args.dry_run:
        print("配置完整，dry-run 模式不推送。")
        return

    run(["gh", "auth", "status"])
    run(["gh", "auth", "setup-git"])
    with tempfile.TemporaryDirectory() as tmp:
        run(["git", "clone", "--branch", branch, repo["remote_url"], tmp])
        for item in os.listdir(SITE):
            if item in IGNORE:
                continue
            src = os.path.join(SITE, item)
            dst = os.path.join(tmp, item)
            if os.path.isdir(src):
                shutil.rmtree(dst, ignore_errors=True)
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns(*IGNORE))
            else:
                shutil.copy2(src, dst)
        run(["git", "add", "-A"], cwd=tmp)
        run(["git", "-c", f"user.name={owner}", "-c", f"user.email={owner}@users.noreply.github.com",
             "commit", "-m", "site: update daily archive and weekly index"], cwd=tmp)
        run(["git", "push", "origin", branch], cwd=tmp)
    print("部署完成:", cfg["pages"]["base_url"])


if __name__ == "__main__":
    main()
