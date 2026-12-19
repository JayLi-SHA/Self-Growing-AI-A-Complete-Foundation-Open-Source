# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
# 落款: JayLi（李嘉·SHA1988） ｜ 钢印: JayLi·SHA1988 ｜ Apache-2.0
"""局部更新 STAMP-MANIFEST.sha256：只刷新本次改动文件的哈希，新增文件追加条目。"""
import hashlib, os

MANIFEST = "STAMP-MANIFEST.sha256"

# 本次改动的交付文件
CHANGED = [
    "README.md",
    "_gen_en_reports.py",
    "core/start-him.bat",
    "core/gen_alignment_report.py",
    "core/gen_audit_report.py",
    "core/gen_e2e_report.py",
    "core/gen_loop_report.py",
    "core/him_e2e_live.py",
    "core/him_teaching_test.py",
    "core/him-observatory.html",
    "core/requirements.txt",   # 新增
]

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

# 读取现有清单，保留头部注释行
with open(MANIFEST, "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

header = [l for l in lines if l.startswith("#")]
entries = {}
order = []
for l in lines:
    if not l or l.startswith("#"):
        continue
    # 格式: <64hex>  <path>
    parts = l.split("  ", 1)
    if len(parts) == 2:
        digest, path = parts
        entries[path] = digest
        order.append(path)

# 更新改动文件
for path in CHANGED:
    if not os.path.exists(path):
        print("跳过（不存在）:", path)
        continue
    nd = sha256(path)
    if path in entries:
        old = entries[path]
        entries[path] = nd
        print("更新:", path, old[:8], "->", nd[:8])
    else:
        entries[path] = nd
        order.append(path)
        print("新增:", path, nd[:8])

# 全量按路径排序重写（与清单既有排序一致）
all_paths = sorted(order)
out = list(header)
for path in all_paths:
    out.append(f"{entries[path]}  {path}")

with open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")

print("清单条目总数:", len(all_paths))
