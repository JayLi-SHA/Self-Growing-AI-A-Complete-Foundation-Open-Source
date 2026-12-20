<!-- Stamp: JayLi·SHA1988 -->
# Code signing policy

**他 Him — Self-Growing AI (open-source reference implementation)**

Free code signing on Windows is provided by [SignPath.io](https://signpath.io), certificate by [SignPath Foundation](https://signpath.org). The certificate is issued to SignPath Foundation; the private key is generated and stored on the Foundation's HSM and is never held by this project. Signing proves that the distributed binary was built from this repository's source in a GitHub-hosted workflow — it does not transfer or alter authorship, copyright, or the author's signature and stamp.

> 中文说明：Windows 上的免费代码签名由 SignPath.io 提供，证书由 SignPath Foundation 持有。证书签发给基金会，私钥存于基金会 HSM，本项目不持有私钥。签名只证明"安装包确实由本仓库源码在 GitHub 托管环境构建"，不改变作品的著作权、署名权，也不改动作者的落款与钢印。

## Roles

Roles below implement the review and approval flow required by the SignPath Foundation terms. In this single-maintainer project the author holds these roles; as the contributor base grows, reviewer and approver roles can be separated without changing this policy.

- **Committers / reviewers**: [JayLi（李嘉·SHA1988）](https://github.com/JayLi-SHA) — authors and reviews pull requests.
- **Approvers**: [JayLi（李嘉·SHA1988）](https://github.com/JayLi-SHA) — approves each signing request in the SignPath panel before a release is published.

> 中文说明：本项目为单人维护，作者同时担任提交者、审阅者与批准者；每次签名请求在 SignPath 面板由批准者人工确认后才发布。随着贡献者增加，审阅与批准角色可拆分，本策略不变。

## Privacy statement

This program will not transfer any information to other networked systems unless specifically requested by the user or the person installing or operating it.

> 中文说明：除非用户或安装、操作者主动请求，本程序不会向其他联网系统传输任何信息。

## What signing does and does not change

- **Does**: let Windows identify the publisher of the installer and verify the file was not tampered with after signing; reduce SmartScreen "unknown publisher" friction as reputation accrues.
- **Does not**: change the license, the author signature **JayLi（李嘉·SHA1988）**, the stamp **JayLi·SHA1988**, or the attribution to upstream OpenBuddy. These remain exactly as recorded in `ATTRIBUTION.md`, `NOTICE`, `THIRD_PARTY_NOTICES.md`, and the source headers covered by `STAMP-MANIFEST.sha256`.

## Attribution (unchanged)

- Author signature: **JayLi（李嘉·SHA1988）**
- Stamp: **JayLi·SHA1988**
- The desktop shell under `shell/` is derived from [OpenBuddy](https://github.com/louloulin/OpenBuddy) (MIT License). Upstream copyright and license text are preserved in `shell/LICENSE`. Full attribution: see `ATTRIBUTION.md` and `THIRD_PARTY_NOTICES.md`.

---

**JayLi（李嘉·SHA1988）** · `JayLi·SHA1988`
