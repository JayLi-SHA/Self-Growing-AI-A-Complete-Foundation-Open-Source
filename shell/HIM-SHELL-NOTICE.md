# Him Shell — Derivative Attribution Notice

Integration attribution: **JayLi（李嘉·SHA1988）** · Stamp: **JayLi·SHA1988**

This desktop shell is derived from **OpenBuddy** (`louloulin/OpenBuddy`), Copyright (c) 2026 OpenBuddy contributors, licensed under the **MIT License**. The upstream copyright notice and the full license text are retained in `LICENSE`. MIT has no version number; "MIT 2.0" is not a valid license name.

OpenBuddy remains the upstream base of this shell. Its underlying codebase, architecture and design lineage are **not** represented as ours. We claim only the integration modifications listed below.

## Scope of modifications in this repository

- Product and distribution identity: application id `app.sha1988.him.shell`, product name, menu/tray text, package description, installer name and desktop shortcut name.
- Body integration: launch and reclaim `core/him_bridge.py` with the desktop shell, point conversation requests to the local body bridge, clear the shell persona/system layer before forwarding, and expose body metadata through public interfaces.
- Observatory and display layer: passive read-only panels for activity, provenance, dreams, checkup and behavior; observatory page and metadata dropdowns.
- Capability catalog: shell tools are exposed to the body through a public capability catalog.
- Packaging: electron-builder / NSIS resources, portable build and runtime data guidance.
- Documentation and verification notes describing the boundary between the OpenBuddy-derived shell and the separately licensed body.

## Preserved upstream elements

- Upstream package names and scopes (`@openbuddy/*`), environment variable names (`OPENBUDDY_*`), global objects such as `window.openbuddy`, import paths, and core UI/engineering structure are intentionally preserved where changes would break compatibility or misattribute origin.
- The original MIT copyright notice and permission text remain in `LICENSE`.

## Boundary

The OpenBuddy-derived shell is the interface layer; the body is `core/him_v10.py` and the bridge is `core/him_bridge.py`. The shell communicates through public interfaces. The shell is not presented as a wholly original work, and the body does not claim to be derived from the shell.
