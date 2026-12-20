<!-- Stamp: JayLi·SHA1988 -->
# "Him" shell integration guide

> This file gives the practical steps to connect the shell, models and life-monitoring to the body, plus the full-channel live test results.
> For design background, see the project's architecture notes.

## 1. One-click start

Double-click the desktop `Him.lnk` or `START-HIM.bat` (or `start-him.bat` directly).

The launcher does three things:
1. Probe Ollama (11434); if not running, start it in CPU mode.
2. Start the body bridge: `him_bridge.py --port 11436` (cloud model by default, local fallback).
3. Print the OpenBuddy configuration parameters and probe `/health`.

Data directory: `.him_livedata` under the app folder (the body ledger / raw stream / activity stream live here; not cleared on restart).

## 2. OpenBuddy GUI configuration

OpenBuddy settings → Models → Custom provider:
```
Base URL : http://127.0.0.1:11436/v1
API Key  : anything (not validated locally)
Model ID : him
```

Once configured, typing in the dialog goes through `/v1/chat/completions`.
The shell's tools are reported automatically, and if the status area hooks `GET /him/activity` it can show a "waiting for model / generating / deep thinking / running command" dropdown.

## 3. Cloud / local model selection

The bridge accepts one of three mutually exclusive muscles:
- `--cloud-endpoint / --cloud-key / --cloud-model` (or the `HIM_CLOUD_*` environment variables) — cloud model.
- `--ollama <model>` — local Ollama model.
- neither — offline stub.

The key is read from the environment and never written to disk. The model shown to the shell is always `him`; the actual muscle runs behind the bridge.

## 4. Life-monitoring attachment

The life-monitoring system connects through `POST /him/body {action}`. Attach readings when a source is available; if a source cannot be read, it is simply absent and never raises an error. The interface is ready; no hardware model is hard-coded.

## 5. Full-channel live test results

Script: `him_e2e_live.py` · Evidence: `him_e2e_live_report.json`

**Verdict: 18 PASS / 0 FAIL** (real model, not a Stub)

| Group | Measured item | Result |
|---|---|---|
| A Health | health, OpenAI model discovery | 2/2 |
| B Conversation main channel | real model answer (5.9s), stub=False, topic parsing, speech cleared, 5 kinds of hands | 5/5 |
| C Capability / activity stream | hands carry usage metadata, activity stream three-lane dropdown | 2/2 |
| D Passive wake / introspect / fork | GUI wake, introspection lane, fork lane | 3/3 |
| E Body bus | minimal PC body, tick direct to loss surface, life-monitoring attach/detach | 4/4 |
| F Status readback | body checkup, full-channel pending | 2/2 |

## 6. Boundaries (not included this round per the user's ruling)
- L3 training port opened later.
- Full life-monitoring system not connected (`POST /him/body` interface is ready).
- Meta-cell detach gate retained.
