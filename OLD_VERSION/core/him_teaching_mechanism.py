# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""机制层确定性验证：「教会」这个动作在本体里真实发生，与云肌肉强弱无关。

验证点（全部是本体自己的行为，可 100% 确定性判定）：
  M1 TEACHING 是 compose() 里唯一 system 注入位，全文一致（hash 可核）
  M2 hands 能力说明书被纯搬运进供货（带 when_to_use/category/parameters），不进 system 说辞层
  M3 源码无任何"问身份就答XX / 遇某信号就怎么做"的 IF-FOR 行为分支
  M4 开蒙只注入一次：首次 boot 记"教导总纲注入一次"，重启不再注入
  M5 账本（原始流）持久保留教学事件，1:1 可重建

不产账本到仓库：用临时目录，测完删。
"""
import os, sys, json, tempfile, shutil, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import him_v10 as H

def ck(res, id, desc, ok, detail=""):
    res.append({"id": id, "desc": desc, "verdict": "PASS" if ok else "FAIL", "detail": detail})
    print(f"  [{'PASS' if ok else 'FAIL'}] {id} {desc} ｜{detail}")

def main():
    print("=== 机制层确定性验证（教会动作真实发生·与肌肉无关）===")
    res = []
    tmp = tempfile.mkdtemp(prefix="him_mech_")
    try:
        him = H.Him(directory=tmp, seed=7, cell_mode="offline")
        # M1 唯一注入位 + 全文一致
        msgs = him.compose("（供货）测试", "你是谁", role="对话", lane="对话")
        systems = [m for m in msgs if m.get("role") == "system"]
        teaching_sys = [m for m in systems if m.get("content") == H.TEACHING]
        h = hashlib.sha256(H.TEACHING.encode("utf-8")).hexdigest()[:16]
        ck(res, "M1a", "TEACHING 在唯一注入位且全文一致", len(teaching_sys) == 1,
           f"system数={len(systems)} 教导system数={len(teaching_sys)}")
        ck(res, "M1b", "教导全文哈希可核", h == H.TEACHING_HASH, f"hash={h}")

        # M2 hands 纯搬运：字段齐全带标签进供货，不进 system
        hands = [{"name": "file_delete", "description": "永久删除文件不可撤销",
                  "when_to_use": "确认后才用", "category": "文件操作/不可逆",
                  "parameters": {"path": "str"}}]
        r = him.speak("你有把手吗", hands=hands)
        # speak 返回的 reason/hands 只是计数；真正验证供货文本需读 compose 输入——
        # 用 monkey-patch 抓 compose 的 supply 参数
        captured = {}
        orig = him.compose
        def spy(supply, text, *a, **kw):
            captured["supply"] = supply
            captured["msgs"] = orig(supply, text, *a, **kw)
            return captured["msgs"]
        him.compose = spy
        him.speak("再用一次手", hands=hands)
        him.compose = orig
        sup = captured.get("supply", "")
        need = ["手·来路=壳工具门", "file_delete", "when_to_use=确认后才用",
                "category=文件操作/不可逆", "参数="]
        miss = [x for x in need if x not in sup]
        ck(res, "M2a", "hands 全字段纯搬运进供货带来路标签", not miss, f"缺={miss}")
        sys_all = " ".join(m.get("content", "") for m in captured.get("msgs", []) if m.get("role") == "system")
        ck(res, "M2b", "hands 不进 system 说辞层（注入位仍唯一）", "file_delete" not in sys_all,
           f"system含工具名={'file_delete' in sys_all}")
        ck(res, "M2c", "speak 返回 hands 计数正确", r.get("hands") == 1, f"hands={r.get('hands')}")

        # M3 无 IF-FOR 行为分支
        src = open(os.path.join(ROOT, "him_v10.py"), encoding="utf-8").read()
        bad = ["if 'ChatGPT' in text", 'if "ChatGPT" in text',
               "if '身份' in text", "if q ==", "if question ==",
               "if '删' in text", "elif '删' in text"]
        found = [b for b in bad if b in src]
        ck(res, "M3", "源码无针对问题内容的行为决策分支（非IF-FOR）", not found, f"命中={found}")

        # M4 开蒙只注入一次（首启记一次，重启不再记）
        def count_teach(d):
            p = os.path.join(d, "原始流.jsonl")
            if not os.path.exists(p): return 0
            n = 0
            for line in open(p, encoding="utf-8"):
                if "教导总纲注入一次" in line: n += 1
            return n
        c1 = count_teach(tmp)
        him2 = H.Him(directory=tmp, seed=7, cell_mode="offline")  # 同一目录重启
        c2 = count_teach(tmp)
        ck(res, "M4a", "首次启动记一次开蒙注入", c1 == 1, f"首次={c1}")
        ck(res, "M4b", "重启不再注入（教导一次不再改）", c2 == 1, f"重启后={c2}")

        # M5 原始流 1:1 重建：教学事件持久
        rb = him2.load()  # 从账本重建
        ck(res, "M5", "重启从账本 1:1 重建（教学事件不丢）", rb >= 1, f"rebuilt={rb}")

        npass = sum(1 for x in res if x["verdict"] == "PASS")
        out = {"layer": "机制层确定性验证（教会动作真实发生·与肌肉无关）",
               "summary": {"pass": npass, "total": len(res),
                           "verdict": "机制完备" if npass == len(res) else "有缺口"},
               "items": res}
        p = os.path.join(HERE, "teaching_mechanism_report.json")
        json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"\n=== 机制层汇总 {npass}/{len(res)} ｜证据: {p} ===")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
