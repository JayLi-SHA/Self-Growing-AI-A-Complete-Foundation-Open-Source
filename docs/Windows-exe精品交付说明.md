# 他·Him — Windows exe 精品交付说明

> 从"桌面快捷方式指向 `.bat`、名字叫『启动他』"升级为**正经 Windows 安装器 + 产品级 exe + 自动创建桌面快捷方式**。
> 版本 v1.2.4 · 打包日期 2026-12-19 · 产物经真机闭环验证。

---

## 一、交付物（桌面 `AI` 文件夹）

| 文件 | 说明 |
|---|---|
| `他·Him-1.2.4-win-x64.exe` | **NSIS 安装包（154MB）**，双击安装，自动建桌面/开始菜单快捷方式 |
| `OpenBuddy-源码/OpenBuddy-main/release/他·Him-1.2.4-win-x64.exe` | 同源构建产物（含 blockmap，可供更新源使用） |
| `OpenBuddy-源码/OpenBuddy-main/release/win-unpacked/他·Him.exe` | 免安装绿色版（238MB），双击即用，不写注册表 |

桌面已生成正经快捷方式 **`他·Him.lnk`**，指向安装后的 `他·Him.exe`（含产品图标）。
旧的 `启动他.lnk`（指向 bat）与桌面 `START-HIM.bat` 已清理，备份在 `AI/_旧启动器备份/`。

---

## 二、用户体验：双击就走完整链路（不是对讲机空壳）

壳的 provider 预置指向 `http://127.0.0.1:11436/v1`（本体桥接）。过去双击壳若桥接没起，就是连不上的空壳。
现在 **exe 主进程启动时自动拉起本体桥接**：

```
双击桌面「他·Him」
   └→ 主进程 ensureBodyBridge()（机械接线，非行为决策）
        ├→ 探活 127.0.0.1:11436 /health
        ├→ 已在线：直接复用，不重复拉起
        └→ 未在线：spawn <安装目录>/resources/him_bridge.py --port 11436
             └→ 本体 him_v10.py（被动系统，锁死本地）
   (窗口关闭/退出时自动 kill 桥接子进程，不留僵尸)
```

**关键性质（守大纲分界）**：
- 这是**机械接线**：探活→拉起→回收，不含任何"信号来了怎么处理"的 IF-FOR 行为规则。
- 不碰 engine / memory / system 注入——被动/主动分界不动。
- 本体脚本（`him_bridge.py` + `him_v10.py`）随安装包分发到 `resources/`，与主进程同目录，Python 自动从脚本目录加载 him_v10。

---

## 三、元格肌肉：云（强）/ 本地（弱）/ 离线（安全默认）三选一

本体 L3 自身权重为空，需外接"肌肉"才能出真答案。三种模式，可拔插：

| 模式 | 配置方式 | 行为 |
|---|---|---|
| **云肌肉**（推荐，gpt-6.1-sol） | 设系统环境变量 `HIM_CLOUD_KEY` / `HIM_CLOUD_ENDPOINT` / `HIM_CLOUD_MODEL` | 桥接走 `CellCloud`，真答案、非替身 |
| 本地肌肉（Ollama） | 不设云 KEY，本机起 Ollama（gemma4:e4b） | 桥接 `--ollama` 走本地模型 |
| 离线替身（安全默认） | 什么都不设 | 返回降级拼装答案，`stub=true` 如实上报 |

**KEY 绝不落盘**：只从环境变量读，源码/配置/文档/安装包内全文扫描均无 KEY。
设一次用户级环境变量（重启 exe 生效）：
```
HIM_CLOUD_KEY=<你的KEY>
HIM_CLOUD_ENDPOINT=http://<your-cloud-endpoint>:8080/v1/chat/completions
HIM_CLOUD_MODEL=gpt-6.1-sol
```

**命名红线**：本体 = 我们的 AI（him_v10 机制）；云/本地模型 = 元格肌肉（可拔插），绝不叫本体。GUI 中 provider 显示"他 Him · 本体接入"、模型显示"元格肌肉·云 gpt-6.1-sol·可拔插"。

---

## 四、真机验证证据（全部实测，非纸面）

在**正式安装路径** `C:\Users\Administrator\AppData\Local\Programs\openbuddy\` 下，用安装后的 exe 完整闭环验证：

1. GUI 从 `file:///.../Programs/openbuddy/resources/app.asar/dist/index.html` 加载，标题"他·Him" v1.2.4，WorkBuddy 蓝本侧边栏（专家·技能·连接器/自动化/资料库/项目/发现）完整渲染。
2. **桥接自启**：11436 监听 True，进程命令行 = `"C:\Program Files\Python310\python.exe" ...\openbuddy\resources\him_bridge.py --port 11436`（确认来自安装目录）。
3. **真对话**：POST `/v1/chat/completions` 返回本体答案，`stub`/`cell_mode` 如实上报。
4. **退出回收**：关闭 GUI 后桥接进程被 kill，11436 释放，无僵尸。
5. **安装包完整性**：注册表卸载项"他·Him 1.2.4"，桌面 `他·Him.lnk` + 开始菜单项，本体脚本随包。
6. **回归**：主考卷 97/0、守环 55/0、X/Y 仓库纪律 4/4，全绿。

---

## 五、上架前可选打磨项（非阻塞）

- **代码签名**：当前无签名证书，安装器会显示"未知发布者"。上架 GitHub Release 建议配 EV 证书签名（electron-builder 加 `certificateFile`/`sign` 即可）。
- **更新源**：exe 首次启动有 `update_feed_http_400` 非致命警告（更新源地址不可达），可通过 `OPENBUDDY_UPDATE_FEED` 配置或关闭，不影响本体。
- **账本持久化**：桥接数据目录默认用临时目录（每次启动全新账本）。如需跨会话"成长"留存，设 `HIM_BRIDGE_DATA=<固定目录>`。
- **免安装绿色版**：`release/win-unpacked/` 整目录可打包为 zip 分发，适合不想安装的用户。

---

## 六、改动文件与回退

改动均备份（`.himbaksrc` / `.himbaksrc2` / `package.json.himbaksrc`），可一键回退：
- `apps/desktop/src/main/index.ts` — 加 `ensureBodyBridge()`/`stopBodyBridge()`（机械接线）
- `electron-builder.yml` — 加 `extraResources`（本体脚本随包）
- `package.json` — 补 `author` 元数据
- 重新构建：`node apps/desktop/scripts/build-electron.mjs`
- 重新打包：`npx electron-builder --win nsis --publish never`（配国内镜像）
