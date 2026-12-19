# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""
brand_shell.py — 给 OpenBuddy 壳造「他」自己的署名（MIT 授权内）。

大纲依据（_rebuild/v10_outline.txt 原文）：
  [323] 权限开关状态变更恒写入原始流 = 代码变更前置签名。
  [241] 壳之分：泡在壳的说辞里 vs 壳只是对讲机 —— 本脚本只换壳的身份牌，
        不碰说辞层注入位 him_bridge.py，不碰本体 him_v10.py。
  [299] 端点指向自有后台 —— 由 him_bridge.py 负责，本脚本不碰。

改什么（只换显示字符串 + 安装包身份，一律不碰逻辑）：
  · appId / productName（electron-builder.yml）
  · app.setName / 菜单 / 托盘 / 描述（显示文本）
绝不改：OPENBUDDY_* 环境变量名、@openbuddy/* 包名、
        window.openbuddy 全局、import 路径 —— 改了会破坏功能。

可回退：每个文件首次改动前备份为 <file>.himbaksrc；--revert 一键还原。
用法：
  python brand_shell.py --root <OpenBuddy-main目录> --check   # 预演，看命中
  python brand_shell.py --root <...>                          # 实际改署名
  python brand_shell.py --root <...> --revert                 # 回退到原始
"""
import argparse, os, sys

BRAND = "他·Him"
APPID = "app.sha1988.him.shell"

# (相对路径, 旧串, 新串, 期望命中数)
EDITS = [
    ("electron-builder.yml",
     "appId: app.openbuddy.desktop",
     f"appId: {APPID}", 1),
    ("electron-builder.yml",
     "productName: OpenBuddy",
     f"productName: {BRAND}", 1),
    ("package.json",
     '"description": "OpenBuddy — Your buddy. On your machine. A local-first desktop AI workspace powered by Pi, with BYOK keys, tool approvals and a workbench for your artifacts.",',
     '"description": "他·Him — 本地自成长 AI 的对讲机壳（OpenBuddy MIT 衍生）。本体 him_v10.py 锁本地，本壳只做对话窗与状态下拉。",', 1),
    ("apps/desktop/src/main/index.ts",
     "app.setName('OpenBuddy');",
     f"app.setName('{BRAND}');", 1),
    ("apps/desktop/src/main/menu.ts",
     "{ label: 'OpenBuddy', submenu: [{ role: 'about' as const, label: '关于 OpenBuddy' }, { type: 'separator' as const }, { role: 'hide' as const, label: '隐藏 OpenBuddy' }, { role: 'hideOthers' as const, label: '隐藏其他' }, { type: 'separator' as const }, { role: 'quit' as const, label: '退出 OpenBuddy' }] }",
     "{ label: '他·Him', submenu: [{ role: 'about' as const, label: '关于 他·Him' }, { type: 'separator' as const }, { role: 'hide' as const, label: '隐藏 他·Him' }, { role: 'hideOthers' as const, label: '隐藏其他' }, { type: 'separator' as const }, { role: 'quit' as const, label: '退出 他·Him' }] }", 1),
    ("apps/desktop/src/main/tray.ts",
     "this.tray.setToolTip('OpenBuddy');",
     f"this.tray.setToolTip('{BRAND}');", 1),
    ("apps/desktop/src/main/tray.ts",
     "{ label: '打开 OpenBuddy', click: () => this.actions.show() },",
     f"{{ label: '打开 {BRAND}', click: () => this.actions.show() }},", 1),
    ("apps/desktop/src/main/tray.ts",
     "{ label: '退出 OpenBuddy', click: () => this.actions.quit() },",
     f"{{ label: '退出 {BRAND}', click: () => this.actions.quit() }},", 1),
    ("apps/desktop/src/main/tray.ts",
     "托盘菜单提供「打开 OpenBuddy / 退出 OpenBuddy」。",
     f"托盘菜单提供「打开 {BRAND} / 退出 {BRAND}」。", 1),
]

NOTICE = """他·Him 壳 — 衍生署名声明
================================
本安装包由 OpenBuddy（louloulin/OpenBuddy，MIT License）衍生改造而来。
遵循 MIT 授权，保留原版权声明与许可全文（见 LICENSE）。

改动范围（仅显示身份，不动功能、不动界面结构）：
  · 安装包 appId: {appid}
  · 显示名 productName / app.setName / 菜单 / 托盘: {brand}
  · 包描述：标注本体 him_v10.py 与桥接层 him_bridge.py 的关系

三层红线（大纲 [241][299][323]）：
  · 本体 him_v10.py 锁本地：权重/账本/原始流/LOSS/通道，一个字不改。
  · 说辞层注入位在 him_bridge.py：壳的 system 人格一律清空，本脚本不碰。
  · 工具门并联保留：壳的 tools 作为「手的说明书」原样搬运，本脚本不碰。
  · 端点指向自有后台 him_bridge.py，本脚本不碰。

未改（改动会破坏功能，故意保留）：
  OPENBUDDY_* 环境变量名、@openbuddy/* 包名、window.openbuddy 全局、import 路径。

回退：python brand_shell.py --root <源码目录> --revert
"""


def bak_path(p):
    return p + ".himbaksrc"


def read(p):
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)


def do_check(root):
    problems = []
    for rel, old, new, expect in EDITS:
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            problems.append(f"[缺失] {rel}")
            continue
        n = read(p).count(old)
        flag = "OK" if n == expect else "!!"
        print(f"  {flag} {rel}: 命中 {n}/{expect}  [{old[:36]}]")
        if n != expect:
            problems.append(f"[命中数不符] {rel}: {n} != {expect}")
    return problems


def do_apply(root):
    for rel, old, new, expect in EDITS:
        p = os.path.join(root, rel)
        s = read(p)
        n = s.count(old)
        if n == 0:
            print(f"  跳过 {rel}（已改过或未命中）")
            continue
        if n != expect:
            print(f"  警告 {rel}: 命中 {n}!={expect}，跳过以防误伤")
            continue
        b = bak_path(p)
        if not os.path.exists(b):
            write(b, s)  # 只在首次备份，保留最原始版本
        write(p, s.replace(old, new))
        print(f"  改署名 {rel}: {old[:30]} -> {new[:30]}")
    np = os.path.join(root, "HIM-SHELL-NOTICE.md")
    write(np, NOTICE.format(appid=APPID, brand=BRAND))
    print(f"  写声明 HIM-SHELL-NOTICE.md")


def do_revert(root):
    cnt = 0
    for rel, old, new, expect in EDITS:
        p = os.path.join(root, rel)
        b = bak_path(p)
        if os.path.exists(b):
            write(p, read(b))
            os.remove(b)
            cnt += 1
            print(f"  还原 {rel}")
    np = os.path.join(root, "HIM-SHELL-NOTICE.md")
    if os.path.exists(np):
        os.remove(np)
    print(f"  已还原 {cnt} 个文件；衍生声明已删除")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="OpenBuddy-main 源码根目录")
    ap.add_argument("--check", action="store_true", help="只预演不落盘")
    ap.add_argument("--revert", action="store_true", help="回退到改前")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print(f"目录不存在: {root}")
        sys.exit(2)
    print(f"品牌化目标: {root}")
    print(f"品牌: {BRAND}  appId: {APPID}")
    if args.revert:
        do_revert(root)
    elif args.check:
        probs = do_check(root)
        print("预演通过：可安全改署名" if not probs else "预演有问题：\n" + "\n".join(probs))
        sys.exit(1 if probs else 0)
    else:
        do_apply(root)
        print("完成：仅显示身份已改，功能/界面/本体未动。")


if __name__ == "__main__":
    main()
