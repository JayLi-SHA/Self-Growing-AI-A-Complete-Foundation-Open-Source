# Third-party notices

本仓库包含以下第三方组件。各自的版权与许可声明原样保留在对应目录，本文件仅作汇总说明。

## OpenBuddy 桌面壳（`shell/`）

- **上游**：louloulin/OpenBuddy — https://github.com/louloulin/OpenBuddy
- **版权**：Copyright (c) 2026 OpenBuddy contributors
- **许可**：MIT License（无版本号；注意 MIT 不存在 "2.0" 版本）
- **许可全文**：见 `shell/LICENSE`
- **本仓库的改动**：仅作接入改动（应用 id、显示名、菜单/托盘文案、包描述、指向自有桥接端点），
  详见 `shell/HIM-SHELL-NOTICE.md`。未改动上游包名、环境变量名与全局对象。
- **边界**：壳通过 `core/him_bridge.py` 暴露的公开接口与本体通信，互不构成衍生关系。
- **WorkBuddy** 是腾讯的产品；本项目是独立的社区开源项目，与腾讯不存在隶属、背书或赞助关系。

## 运行时模型（未打包）

本仓库**不包含**任何模型权重，也不包含 Ollama。使用者若自行接入：

- 本地 Ollama：使用者自行安装（https://ollama.com），许可遵循 Ollama 及所选模型各自的条款。
- 云端点：任意 OpenAI 兼容端点，KEY 仅经环境变量注入、不落盘；可用性与许可由提供方负责。

这些外接模型是"可拔插的肌肉"，不是本体，也不在以本仓库 Apache-2.0 授权的参考实现代码范围内。
