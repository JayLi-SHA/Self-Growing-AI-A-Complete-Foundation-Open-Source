# Third-party notices

Repository stamp: **JayLi·SHA1988**

This repository contains the following third-party components. The copyright and license
statements of each are preserved verbatim in the corresponding directory; this file is a summary only.

## OpenBuddy desktop shell (`shell/`)

- **Upstream**: louloulin/OpenBuddy — https://github.com/louloulin/OpenBuddy
- **Copyright**: Copyright (c) 2026 OpenBuddy contributors
- **License**: MIT License (no version number; note that MIT has no "2.0" version)
- **Full license text**: see `shell/LICENSE`
- **Modifications in this repository**: product identity (application id, display name, menu/tray
  text, package description, installer and shortcut names); body integration (bridge auto-start
  and cleanup, endpoint pointing to `core/him_bridge.py`, persona/system layer cleared before
  forwarding); observatory and passive metadata panels; capability mapping; packaging resources;
  and boundary documentation. See `shell/HIM-SHELL-NOTICE.md`. Upstream package names, environment
  variable names, global objects and import paths were preserved where changes would break
  compatibility or misattribute origin.
- **Boundary**: the shell communicates with the body through the public interfaces exposed by
  `core/him_bridge.py`; neither constitutes a derivative of the other.
- **WorkBuddy** is a Tencent product; this project is an independent community open-source
  project with no affiliation, endorsement or sponsorship by Tencent.

## Runtime models (not bundled)

This repository **contains no model weights and no Ollama**. If a user connects them:

- Local Ollama: installed by the user (https://ollama.com); licensing follows the terms of Ollama
  and the chosen model respectively.
- Cloud endpoint: any OpenAI-compatible endpoint; the KEY is injected only via environment
  variables and never written to disk; availability and licensing are the provider's responsibility.

These external models are "pluggable muscles", not the body, and are outside the scope of the
reference implementation code licensed under this repository's Apache-2.0.
