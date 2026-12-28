# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
# 落款: JayLi（李嘉·SHA1988） ｜ 钢印: JayLi·SHA1988 ｜ Apache-2.0
"""局部更新 STAMP-MANIFEST.sha256：刷新本次 He 本体桥接预置改动的 4 个文件。"""
import hashlib

MANIFEST = "STAMP-MANIFEST.sha256"
CHANGED = [
    "shell/apps/desktop/src/main/index.ts",
    "shell/apps/desktop/src/main/body-bridge-seed.ts",
    "shell/apps/desktop/src/main/body-bridge-seed.test.ts",
    "shell/packages/services/src/providers/provider-presets.ts",
]

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

lines = open(MANIFEST, "r", encoding="utf-8").read().splitlines()
header = [l for l in lines if l.startswith("#")]
entries = {}
order = []
for l in lines:
    if not l or l.startswith("#"):
        continue
    parts = l.split("  ", 1)
    if len(parts) == 2:
        entries[parts[1]] = parts[0]
        order.append(parts[1])

for path in CHANGED:
    nd = sha256(path)
    if path in entries:
        print("更新:", path, entries[path][:8], "->", nd[:8])
    else:
        print("新增:", path, nd[:8])
        order.append(path)
    entries[path] = nd

all_paths = sorted(order)
out = list(header) + [f"{entries[p]}  {p}" for p in all_paths]
open(MANIFEST, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("清单条目总数:", len(all_paths))
