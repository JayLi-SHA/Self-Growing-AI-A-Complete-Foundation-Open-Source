# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""同步 STAMP-MANIFEST.sha256：对 git 工作区变更/新增文件重算 sha256 并更新清单。
用整行文本替换，不缓存行号（避免插入新行后索引位移写错位置）。"""
import hashlib
import os
import subprocess

MANIFEST = "STAMP-MANIFEST.sha256"


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    changed = subprocess.check_output(
        ["git", "status", "--porcelain", "-uall"], text=True
    ).splitlines()
    paths = set()
    for line in changed:
        if len(line) < 4:
            continue
        p = line[3:].strip().strip('"')
        if " -> " in p:
            p = p.split(" -> ", 1)[1]
        if p and p not in (MANIFEST, "_sync_manifest.py") and not os.path.isdir(p):
            paths.add(p)

    body = open(MANIFEST, encoding="utf-8").read()
    lines = body.splitlines()
    existing = set()
    for line in lines:
        if not line.startswith("#") and "  " in line:
            existing.add(line.split("  ", 1)[1])

    updated = added = 0
    for p in sorted(paths):
        if not os.path.exists(p):
            continue
        entry = f"{sha(p)}  {p}"
        if p in existing:
            # 整行替换：逐行重建，只替换末尾路径精确匹配的那一行
            lines = [entry if (not l.startswith("#") and "  " in l and l.split("  ", 1)[1] == p) else l for l in lines]
            updated += 1
        else:
            insert_at = len(lines)
            for i, l in enumerate(lines):
                if l.startswith("#") or "  " not in l:
                    continue
                if l.split("  ", 1)[1] > p:
                    insert_at = i
                    break
            lines.insert(insert_at, entry)
            existing.add(p)
            added += 1

    with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"清单更新：更新 {updated} 条，新增 {added} 条")


if __name__ == "__main__":
    main()
