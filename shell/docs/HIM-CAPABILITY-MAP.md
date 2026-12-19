# 他·Him 壳能力归位判定表（桥接前置 · 唯一依据）

> 判据：大纲四色标签 + 三层红线（被动=本体 him_v10.py、【引】教导注入位唯一、【长】成长区不写代码）。
> 核心界线：**本体是 him_v10.py（被动系统），模型只是元格肌肉，执行永远外挂，记忆/成长归被动侧。**
> 壳（OpenBuddy/Pi SDK）自带能力很强，但大多是"模型当主体"的主流主动架构——借用其步骤，重归其通道，绝不照搬其架构。

## 判定口径

- 【借用】纯手脚 / 界面 / 管线，不碰被动系统，可直接保留。
- 【重桥接】能力有用，但实现混淆了被动/主动，必须改接法或改归属后才能用。
- 【关掉】直接违反大纲红线（第二记忆通道 / 系统提示词多注入位 / 模型当主体），在本体链路中禁用。

## 逐项判定

| 壳能力（代码位置） | 原生做法 | 判定 | 归位到我们的哪条通道 |
| :--- | :--- | :--- | :--- |
| 对话 / 流式 / Markdown（chat-core, chat） | 模型直接生成 | 【重桥接】端点指向 him_bridge 11436 | 对话通道；模型=元格肌肉自产，system 只留教导 |
| 工具审批与分级授权（approvals） | 模型调 ob_*，人批准 | 【借用】 | 工具门并联（手的能力说明书搬运给本体，用不用归他） |
| ob_docx/xlsx/pptx（office.ts） | 模型调工具产 OOXML | 【借用】 | 执行外挂（手脚），产物入账 |
| 文件预览 / 检查点 / 还原（artifacts） | 壳内管线 | 【借用】 | 纯显示/产物层 |
| 会话列表 / 分叉 / 重试 / 压缩（sessions） | 壳内状态 | 【借用】 | 显示层；真相源仍是本体原始流 |
| MCP / 连接器配置（pi-bridge, gateway） | 外部工具接入 | 【重桥接】 | 外接模块按类绑定内部通道（软件类走能力接入模块），不进【长】 |
| 模型服务商 / BYOK / 本地模型（models） | 可切模型 | 【重桥接】 | 元格位：本地/云二选一，均标"肌肉·可拔插"，绝不叫本体 |
| 自动化 日/周/月/小时（automation） | 定时触发 | 【借用】 | 属被动侧搭台类，家长设参数不经过元格 |
| 备份恢复 / JSONL 导入导出 / 诊断 | 壳内管线 | 【借用】 | 纯维护层 |
| 手机接入配对（pi-bridge） | 远程端点 | 【借用】 | 对话通道的另一入口 |
| **memory 长期记忆（memory.ts）** | before_agent_start 注入系统提示词 + ob_remember 写盘 + ob_conversation_search | 【关掉/重桥接】 | 违反"系统提示词注入位唯一"和"禁止权重体系外第二记忆通道"。记忆应归本体 L2 关联检索 + 原始流重建，不由壳注入 system |
| **personalization 个性化（personalization.ts）** | before_agent_start 追加称呼/风格/人设/长期指令 | 【关掉/重桥接】 | 违反注入位唯一。这些属"做人的道理/范围"→【引】教导总纲，冷启动一次注入；不得每回合追加 |
| **persona 专家人设（persona.ts）** | 切专家改 system | 【重桥接】 | 专家=外接能力/视角，走能力接入模块，不改本体 system |
| **evolution 进化信号（evolution.ts）** | 回合末写 turn 记录（refs+计数） | 【关掉/重桥接】 | 成长归被动侧 L2 定价→L3 结晶；壳不得自造成长账 |
| **subagent 子会话（subagent.ts）** | 模型开子进程并行 | 【重桥接】 | 对应 M12 分神扩列位，来路=内务；归他自决，不是模型自作主张 |
| render-ui AI2UI 卡片 | 模型发 JSON 壳渲染 | 【借用】 | 纯显示层（只读） |
| 应用推荐 / 技能推荐（recommend） | 只读推荐卡 | 【借用】 | 摆到他面前的供货，用不用归他 |

## 三条执行红线（桥接时必须守住）

1. 本体 system 注入位唯一 = 教导总纲（TEACHING）。壳的 memory/personalization/persona 一律不得追加到本体 system。
2. 工具执行外挂：壳 tools 原样搬"手的说明书"（name/desc/when/params）给本体，用不用、怎么用归他（【长】），不写 IF-FOR。
3. 来路机械填充：对话=对话、壳工具=壳工具门、云/本地模型=元格、生命监测=身体、梦=梦、内务=内务。代码只标来路不判断。

## 结论

壳是 WorkBuddy 的开源同构体，功能骨架齐全（审批/专家/技能/MCP/自动化/办公/备份/诊断/手机），**界面与手脚可直接对标补全**。
但内核是"模型当主体"的 Pi SDK：memory/personalization/persona/evolution/subagent 五个 builtin 会把记忆/人格/成长写进 system 或自造成长账——这些在"他"里必须重桥接到被动侧或关掉，才能守住大纲。

## 云元格接入（2026-12-19 实测通过）

- 本体 `CellHub('cloud')` / `CellCloud(endpoint, api_key, model)` 是原生云肌肉通道，无需改本体。
- 桥接 `him_bridge.py` 新增 `--cloud-endpoint/--cloud-key/--cloud-model`（或环境变量 `HIM_CLOUD_*`），与 `--ollama`、离线三者互斥，均是可拔插肌肉。
- 当前默认云肌肉：`gpt-6.1-sol`，端点 `http://<your-cloud-endpoint>:8080/v1/chat/completions`，KEY 走环境变量不落盘（公司免费额度）。
- 全链路实测：`/v1/chat/completions` 返回 `him.cell_mode=cloud / cell=CellCloud / stub=false`，真答案，对外模型名仍是 `him`（本体），云只是幕后肌肉。
- **必须用 `C:\Program Files\Python310\python.exe`（`py`，带 requests 2.33.1）；系统的 `python` 无 requests 会静默降级。**
- GUI providers.json 显示名标"他 Him 本体（元格肌肉·云 gpt-6.1-sol·可拔插）"，绝不叫本体。
