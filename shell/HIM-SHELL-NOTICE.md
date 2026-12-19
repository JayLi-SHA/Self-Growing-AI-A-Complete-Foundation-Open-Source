他·Him 壳 — 衍生署名声明
================================
本安装包由 OpenBuddy（louloulin/OpenBuddy，MIT License）衍生改造而来。
遵循 MIT 授权，保留原版权声明与许可全文（见 LICENSE）。

改动范围（仅显示身份，不动功能、不动界面结构）：
  · 安装包 appId: app.sha1988.him.shell
  · 显示名 productName / app.setName / 菜单 / 托盘: 他·Him
  · 包描述：标注本体 him_v10.py 与桥接层 him_bridge.py 的关系

三层红线（大纲 [241][299][323]）：
  · 本体 him_v10.py 锁本地：权重/账本/原始流/LOSS/通道，一个字不改。
  · 说辞层注入位在 him_bridge.py：壳的 system 人格一律清空，本脚本不碰。
  · 工具门并联保留：壳的 tools 作为「手的说明书」原样搬运，本脚本不碰。
  · 端点指向自有后台 him_bridge.py，本脚本不碰。

未改（改动会破坏功能，故意保留）：
  OPENBUDDY_* 环境变量名、@openbuddy/* 包名、window.openbuddy 全局、import 路径。

回退：python brand_shell.py --root <源码目录> --revert
