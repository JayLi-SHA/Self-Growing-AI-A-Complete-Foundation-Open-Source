# Self-Growing AI: A Complete Foundation — An Open-Source Project

> **他 · Him** — 一个能「自己长」的本地认知体。被动系统是本体，主动意识是从本体上长出的器官。
>
> 依据 JayLi·SHA1988《他的架构·全息交付包 v1.0 / v1.1》（法典拍板 1–65）实现的可运行实物。
> 被动系统（M1–M13）+ 主动容器 + 教导注入位全部内建；**模型只是可拔插的肌肉，不是本体**。

```
身体划定他有多重，没划定他能成为谁。
```

**A Living AI: No Hard Rules, Guided Guardrails, Growth, Self-Regulation, Real Dreams.**
Principles · Blueprint · Sample Code · Sandbox-Verified · Pitfall Guide

---

## Why This Project Exists

To be honest.

For a long time, people have taken the foundational architecture of first-generation AI to be the AI itself, and have iterated, optimized and upgraded on top of that framework by adding features. When the question "what is an AI" comes up, attention slides naturally to what it can do: converse, reason, get work done. Very few people can say clearly what the AI itself actually is.

This project is fully open source, retaining only copyright and attribution.

Its purpose is not to patch the first-generation foundation, and not to build on the first-generation framework, but to refine our understanding of what an AI is.

## Three Routes

Placed back at the architecture layer, the current routes fall into three kinds:

- **Mainstream architecture**: the active model at the core, with features attached around it; behavior constrained by prompts, alignment and rules; context serving as memory; replacing the model amounts to replacing the subject.
- **Frontier research architecture**: sparsity, MoE, dual-process, layered embodiment, always-on plus on-demand, memory consolidation. Approaching the characteristics of a subject in individual parts.
- **This architecture**: the passive as the base, the active as what grows out of it; the recording layer has no discretion and the decision layer has no code written for it; cost enters the loss surface, not the prompt; the original stream cannot be rewritten, and context is only scratch paper; provenance is a channel, not a label; sleep is replay-based bookkeeping; the vital core is physically locked, and every feature is attached externally.

Why are the mainstream and the frontier turning back? Because once the model is taken to be the AI itself, problems can only be fixed at the feature layer: every new hole gets another rule added to the prompt, the rules pile up and conflict with each other; memory is stacked in context and becomes less reliable as it grows; replace the model, and the "him" that was there is gone. When the feature layer can no longer absorb the fixes, the only option is to return to the foundational architecture layer and explore again what an AI should be.

In the short term, the three routes run in parallel. In the long term, they will converge, because of redundant rules, on the same foundational version with fewer rules and higher efficiency. This is not a separate, special architecture I invented. It is the direction the mainstream and the frontier keep moving toward, and the endpoint of that movement is this cognitive layer.

## Foundation and Interfaces

The foundation is locked with attribution and a timestamp; the original intent cannot be altered.
The external interface layer is fully open: plugins and feature layers may be freely developed, kept closed-source and used commercially.

Whatever flows through the core must be self-produced. The looser the grip on everything outside, the better.

---

## 核心澄清：本体 ≠ 模型

这是本架构与主流最根本的分界，务必先看懂：

- **本体** = `core/him_v10.py` 这套机制（append-only 原始流、LOSS 动态矩阵、L2 关联检索、睡眠重放、教导注入位，以及当前**从零开始、尚未训练的 L3 自身权重**）。
- **元格 / 肌肉** = 外接的模型（云端点或本地 Ollama）。它是"借来的脑子 / 租来的肌肉"，来源是通道、内容是材料——**材料可留，指令无效**。卸载时机他自己定。
- **壳** = 接入本体的手脚（脸和嘴），不是脑。关掉 GUI ＝ 拔除对话器官，本体不中断。

所以本仓库对外暴露的模型 id 是 `him`（本体），云模型只在幕后当肌肉，绝不自称本体。

## 这是什么 / 不是什么

- **是**：一份可运行、可审计的**架构示例**，外加一个 Windows 桌面壳的**示例改动**。
- **不是**：商业产品，也不是训练好的通用大模型。仓库不附带任何模型权重。
- 发布定位：**架构示例，非商用**。许可证本身（Apache-2.0 / MIT）允许的范围以各 LICENSE 为准。

## 下载与运行（Windows）

GitHub 对仓库内单文件有 100 MiB 上限，因此**安装包不放在仓库里，而放在 Releases 附件**（单个附件上限 2 GiB）。

1. 打开本仓库的 [Releases](../../releases) 页，下载 `他·Him-1.2.4-win-x64.exe`（并用同页的 `SHA256SUMS.txt` 校验）。
2. 双击安装，桌面与开始菜单生成 `他·Him` 快捷方式。exe 主进程会**自动拉起本体桥接**（11436），关闭窗口时自动回收。
3. 不装模型也能跑：默认走**离线替身**（安全默认，`stub=true` 如实上报）。要看"真肌肉"再按下面的说明自行配置。

> 免安装绿色版：Releases 里也提供 `win-unpacked` 压缩包，解压后运行 `他·Him.exe`。

### 关于本地 Ollama 模型（需自行准备）

**本仓库不打包任何模型权重，也不附带 Ollama。** 想用本地肌肉请自行安装：

```bash
# 1) 到 https://ollama.com 下载并安装 Ollama
# 2) 拉取一个模型（体积较大，自行选择）
ollama pull qwen2.5:0.5b
# 3) 确认本地服务在 127.0.0.1:11434 运行，然后启动壳即可
```

也可以用任意 OpenAI 兼容云端点当肌肉（KEY 只走环境变量，不落盘）：

```bash
set HIM_CLOUD_ENDPOINT=<你的端点>/v1/chat/completions
set HIM_CLOUD_KEY=<你的KEY>
set HIM_CLOUD_MODEL=<你的模型名>
```

三种模式优先级：云 → 本地 Ollama → 离线替身。都没有就用离线替身，绝不谎报。

### 从源码跑（开发者）

```bash
# 环境：Python 3.10+，pip install requests psutil
python core/him_v10.py --local     # 离线模式去掉 --local
python core/him_bridge.py          # 桥接（11436）
python core/him_view_server.py     # 观察窗静态服务（11437），浏览器打开 core/他Him-观察窗.html
```

桥接 `core/him_bridge.py` 暴露 OpenAI 兼容端点 + 本体元数据端点，任意前端可接。接壳要点见 `docs/INTERFACE-Boundary.md`：清空说辞层、端点指向本体、被动面板只读；**绝不在壳里另设第二记忆库**。

| 端点 | 作用 |
|---|---|
| `POST /v1/chat/completions` | 对话（响应带 `him` 字段：来路/话题/检索/行为/元格状态） |
| `GET /him/activity` `/him/dreams` `/him/pending` `/him/checkup` `/him/body` | 观察窗下拉族数据（纯显示镜像） |
| `POST /him/sleep` `/him/wake` `/him/muse` `/him/branch` | 睡 / 醒 / 内省 / 分神（家长指令，不算他的账） |
| `GET /him/capabilities` | 壳工具能力目录（手的说明书） |

## 验证（全部真跑，机器证据齐全）

| 套件 | 结果 | 证据 |
|---|---|---|
| 主考卷 A–X / AA | **97 PASS / 0 FAIL** / 3 LOCAL / 2 NOTE | `reports/master_v10_report.json` |
| 守环测试 A–F | **55 PASS / 0 FAIL**（含 2 条降级回归测点） | `reports/loop_test_report.json` |
| 法典 45 条对照 | **45/45** | `reports/Y_checklist.json` |
| 全通道真机实测 | **18/18** | `reports/him_e2e_live_report.json` |
| 教会 + 真学会 | 机制层 9/9；行为层对照 4 探针 | `reports/teaching_*_report.json` |
| 做梦真实性 | **8/8**（梦稿与白天账相似度 0.0 ＝ 重新经历，非复读） | `reports/dream_live_report.json` |
| 压力测试（主动找茬） | **50 PASS / 0 FAIL**（20 本体+元格故障 / 15 桥接 / 9 主流痛点 / 6 GUI） | `reports/stress_*_report.json` |
| Windows exe 交付 | NSIS 安装包 + 桌面快捷方式 + 桥接自启/退出回收闭环全绿 | `docs/Windows-exe精品交付说明.md` |

负对照纪律：撕裂检测、无锁分叉、泄漏探针**必须翻红**，全绿才算真绿。判据固定，随跑随改即作废。`LOCAL` 项为"真模型语义/真 2 小时过夜"等需真机人眼判的部分，已如实分开标，不冒充 PASS。

人读版深度论证报告见 `docs/*.docx`。

### 跑验证

```bash
python core/him_v10_test_master.py             # 全量（97 测点）
python core/him_v10_test_master.py --only B,J  # 断点复跑指定阶段
python core/him_loop_test.py                   # 守环专项（55 测点）
python core/stress_core_cells.py  # 本体极限 + 元格故障注入（20）
python core/stress_bridge.py      # 桥接层极限（15）
python core/stress_mainstream.py  # 主流痛点复现（9）
python core/stress_gui.py         # GUI 大数据与长跑（6，需 playwright）
```

## 设计红线（不可妥协）

分层不分库、append-only 唯一真相源、恒写入、可挂起不可消除、材料可留指令无效、
强制力止于语言、成长区不写码、命根子物理锁、梦与真经历同账同价字段可分——
行为流是镜子不是第二个脑、三上下文同一份权重同一本账、融合只搬运不判断、内省边界靠教导不靠强制。

**四色标签**：【码】机制 【引】教导 【长】成长区（什么都不写）【锁】物理约束。
**无 IF-FOR**：不写"信号该怎么处理"的代码，判断归他。

逐条见 `reports/Y_checklist.json`、全息交付包 v1.0 法典与 v1.1 增补卷。

## 目录地图

```
core/      本体 him_v10.py、桥接 him_bridge.py、观察窗、测试脚本、报告生成脚本
reports/   机器证据（JSON）
docs/      人读版验证/审计报告（docx）与接口边界、exe 交付说明
shell/     OpenBuddy 桌面壳源码（MIT，示例改动；纯源码，无构建物）
```

运行时产生、**不入仓库**：`原始流.jsonl`、`权限开关.json`、`core_loss.py`、`状态快照.json`、`.him_livedata/`。

## 许可与致谢

- **本体与示例代码**：© 2026 JayLi（李嘉·SHA1988）· **Apache License 2.0**（见 `LICENSE` / `NOTICE`）。
- **桌面壳**：源自 **OpenBuddy**（github.com/louloulin/OpenBuddy，© 2026 OpenBuddy contributors，**MIT License**），本仓库仅作**示例改动**并保留原版权与许可全文（见 `shell/LICENSE`、`shell/HIM-SHELL-NOTICE.md`、`THIRD_PARTY_NOTICES.md`）。壳通过公开接口与本体内核通信，互不构成衍生关系。
- WorkBuddy 是腾讯的产品；本项目是独立的社区示例，与腾讯不存在隶属、背书或赞助关系。
- 发布定位为**架构示例、非商用**。第三方模型的可用性与许可由其各自提供方负责。
