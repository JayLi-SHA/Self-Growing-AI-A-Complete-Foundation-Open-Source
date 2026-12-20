<!-- Stamp: JayLi·SHA1988 -->
# SignPath Foundation 免费签名 — 申请清单

本文件是给维护者（JayLi）看的**操作清单**：照着填进 signpath.org 申请页即可。技术接线（`release.yml`）已经写好，申请通过后只需在 GitHub 配 secrets/vars，不用改代码。

## 0. 先确认你符合资格（已自查，逐条对照 signpath.org/terms）

| 条件 | 本项目状态 |
|---|---|
| OSI 认可开源许可 | ✅ Apache-2.0（本体）+ MIT（shell 二创） |
| 仓库公开 | ✅ github.com/JayLi-SHA/Self-Growing-AI-A-Complete-Foundation-Open-Source |
| 无专有/闭源组件 | ✅ 无 vendor 目录；依赖均为 OSI 许可 |
| 已公开发布过需要签名的产物 | ✅ v1.2.4 Release 含 Windows exe |
| 活跃维护 + 下载页功能说明 | ✅ README + Releases |
| 构建全程在 GitHub Actions 可验证 | ✅ 已提供 `release.yml`（windows-latest，GitHub 托管 runner） |
| MFA + 角色分离 + 审批流程 | ⚠️ 需你在 GitHub 开启 2FA；角色与审批见 `docs/code-signing-policy.md` |
| 官网有 "Code signing policy" 页面 | ✅ `docs/code-signing-policy.md`（README 已链接） |
| 行为准则 Code of Conduct | ⚠️ 若仓库无 `CODE_OF_CONDUCT.md`，建议补一份（基金会会看） |

## 1. 申请页要填的字段（signpath.org → Apply for Free Code Signing）

- **Repository URL**:
  `https://github.com/JayLi-SHA/Self-Growing-AI-A-Complete-Foundation-Open-Source`
- **Download page URL**:
  `https://github.com/JayLi-SHA/Self-Growing-AI-A-Complete-Foundation-Open-Source/releases`
- **License**: Apache-2.0（本体）/ MIT（桌面壳）
- **Project description**（可直接贴）:
  > 他 Him is a self-growing AI reference implementation with a passive body and a separate desktop shell. The body is Apache-2.0; the desktop shell is an MIT-licensed derivative of OpenBuddy. Windows installers are built and signed entirely in GitHub Actions. Non-commercial, fully open source.
- **联系人**：你的 GitHub 账号邮箱。
- 审核周期：社区反馈多为 1–2 周；基金会会看仓库与下载页。

## 2. 申请前你要做的两件小事

1. **GitHub 开启 2FA**（Settings → Security）。这是基金会硬性要求。
2. **补一份 `CODE_OF_CONDUCT.md`**（如果还没有）。可用 Contributor Covenant 标准模板；这是基金会条款里明确提到的项。

## 3. 获批后：SignPath 面板配置（一次性）

1. 基金会会建好 project 并挂好证书。记下：
   - **Organization ID**（用户菜单 → Organizations）
   - **Project slug**（项目设置里）
2. 确认组织里预置的 **GitHub.com trusted build system** 已链接到本项目（origin verification 的基础）。
3. 给组织装 **SignPath GitHub App** 并授权本仓库（审计/策略评估需要）。
4. 建 **Artifact Configuration**（项目中 → Artifact Configurations → Add → Custom）：
   - slug 建议 `installer`
   - 签名规则里路径匹配 installer exe（`*.exe`），时间戳由 SignPath 自动打。
   - ⚠️ 不要用 `product-name` / `product-version` 强制校验：本项目 productName 是中文 `他·Him`，非 ASCII 在 VERSIONINFO 校验里不可靠。只按文件名匹配即可。
5. 建 **Signing policy**：
   - 先用 `test-signing`（自动批准）联调，跑通后换 `release-signing`（人工批准，正式）。
6. 用户菜单 → **API tokens**：建一个 token（submitter 权限），只给本项目用。

## 4. 获批后：GitHub 仓库配置（一次性）

Settings → Secrets and variables → Actions:

| 类型 | 名称 | 值 |
|---|---|---|
| Secret | `SIGNPATH_API_TOKEN` | 第 3 步建的 token |
| Variable | `SIGNPATH_ORGANIZATION_ID` | Organization ID |
| Variable | `SIGNPATH_PROJECT_SLUG` | Project slug |
| Variable | `SIGNPATH_SIGNING_POLICY_SLUG` | `test-signing` / `release-signing` |
| Variable | `SIGNPATH_ARTIFACT_CONFIGURATION_SLUG` | `installer` |

## 5. 发版时序（配好之后）

```
推 v* 标签 → release.yml 在 windows-latest 构建 exe
           → 上传 artifact → SignPath 签名请求
           → 你（Approver）在 SignPath 面板点批准
           → 签回 → 生成 SHA256SUMS → 创建 Release
```

- 联调期推一个测试标签，用 `test-signing` 自动批准，确认签回的 exe 在属性里有"数字签名"页。
- 正式期切 `release-signing`，每次发布去面板点批准（邮件会通知）。
- **未配置 secrets 时**：`release.yml` 自动走未签名分支，照常发版，不挡更新。

## 6. 落款与钢印（不变）

签名只加一层技术信任，不改动：
- 落款 **JayLi（李嘉·SHA1988）**
- 钢印 **JayLi·SHA1988**
- OpenBuddy 善意署名（`ATTRIBUTION.md` / `THIRD_PARTY_NOTICES.md`）
- 许可证（Apache-2.0 / MIT）与 `STAMP-MANIFEST.sha256`

签回的安装包属性里发布者显示 `SignPath Foundation`，这是证书持有者，不是著作权人。

---

**JayLi（李嘉·SHA1988）** · `JayLi·SHA1988`
