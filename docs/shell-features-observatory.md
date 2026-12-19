<!-- Stamp: JayLi·SHA1988 -->
# Shell feature completion and the "Him Observatory"

> Goal: complete the OpenBuddy display layer using WorkBuddy as the blueprint; pipe the body him_v10's metadata (dreams / activity / provenance / checkup) into the GUI.
> Principle: **borrow steps, not architecture** — only add display mirrors, do not touch body mechanisms; do not import approaches that confuse passive with active.
> Date: 2026-12-19 · Apache-2.0

---

## 1. What was done (incremental, zero breakage)

The OpenBuddy shell is already feature-complete (approval / experts / skills / MCP / automation / office / backup / diagnostics, see `docs/FEATURE-STATUS.md`),
and its Pi SDK core's general agent capability **is naturally cut off when connected to our bridge** — so the core was not deeply modified (that would break experts/skills).
What was added is the one piece the shell truly lacked: **the body observation surface**.

| Deliverable | File | Purpose |
|---|---|---|
| Him Observatory | `him-observatory.html` | WorkBuddy-blueprint body mirror view: conversation window + timeline dropdown family |
| Observatory local server | `him_view_server.py` | hosts the HTML at http://127.0.0.1:11437 |
| Launcher (step 5 added) | `start-him.bat` | one-click start body / bridge / GUI shell / observatory |

## 2. Observatory features (aligned with blueprint M11 + WorkBuddy blueprint)

- **Conversation window**: three work-set switching (conversation / work / introspection); each answer self-annotates a provenance signature (`provenance=…·topic=…·retrieval=N`); reasoning layer folded (retrieval / pending / hand count / topic / meta-cell health).
- **Timeline dropdown family** (required by blueprint M11, same execution-visibility as WorkBuddy):
  - My dreams — full dream-draft echo (a mirror, not a second brain)
  - What he is doing — activity stream, colored by label, channeled by lane (conversation / work / introspection / dream)
  - Reasoning layer — the latest provenance signature and retrieval readings
  - Pending signals — unprocessed signals from the body / housekeeping / dream channels
  - Checkup — real-time body dimension readings (present / absent / loss surface)
  - Permission switches — physical lock state (off by default, core read-only, raw stream append-only)
  - Meta-cell health — external model him, meta-cell mode (cloud muscle / local muscle), implementation, stub observation
- **Data authenticity**: all from real bridge endpoints, not static fake data; when offline via `file://`, falls back to a real-machine captured sample for demonstration.
- **Visuals**: light professional style, single brand-blue accent, monospace font for mechanism readings, status-dot animation; three-column layout with left nav + center conversation + right observation rail.

## 3. New bridge endpoints (all verified on a real machine)

| Endpoint | Method | Purpose |
|---|---|---|
| `/him/dreams` | GET | Dream-draft mirror (reads body mirror_dropdown, zero processing) |
| `/him/sleep` | POST | Parent presses "sleep": forced-triggers the night-loop replay (does not pass through the meta-cell, not charged to him) |
| All endpoints | — | CORS headers added, allowing the local GUI observatory to read cross-origin |

Existing endpoints: `/health` `/v1/models` `/v1/chat/completions` `/him/activity` `/him/wake`
`/him/muse` `/him/branch` `/him/pending` `/him/capabilities` `/him/body` `/him/checkup`.

## 4. Key decision: why the shell's five builtins were not changed (route A)

There was a suspicion that the five builtins `memory / personalization / persona / evolution / subagent` inject memory/persona/growth into system,
violating the blueprint (memory and growth belong to the passive side, single injection slot). The conclusion after **verify first, act later**:

- The bridge `do_POST` takes only `topic` and `text` from the shell request and **completely discards the system messages sent by the shell**;
  then `HIM.speak(text)` internally uses him_v10's own `compose()` to inject the single TEACHING.
- Therefore these five builtins' system injections **never reach the body** — they only take effect when the shell acts as a general agent directly connected to a model.
  When configured to use our bridge (11436), the single-injection-slot property holds naturally.
- Deeply modifying the core would break verified features such as experts/skills — that would be "borrowing the architecture", violating the principle. **So no change; judged naturally isolated.**
- Original backups `him_bridge.py.himbaksrc`, `packages/services/src/settings/pi-settings.ts.himbaksrc` are kept for rollback; pi-settings was in fact not changed (no need).

## 5. Real-machine verification evidence

Run with the cloud meta-cell on a real model, playwright connected to the observatory over http:

- `conn=body online`; real conversation through the cloud meta-cell; provenance signature `provenance=conversation·topic=bridge-session·retrieval=3`.
- After triggering `/him/sleep` on the spot: 6 activity items (channeled), 4 real dream drafts in full, live checkup readings.
- No JS errors on the page; CORS fetch succeeded; both `file://` offline fallback and http-connected modes verified.
- Evidence: `him_v10_pkg/observatory_live.png`, `him_v10_pkg/observatory_screenshot.png`,
  `him_v10_pkg/test_observatory_live.py`, `him_v10_pkg/him_gui_sample.json`.

## 6. Known boundaries (recorded honestly)

- Cloud-muscle answers may still call themselves "AI model / ChatGPT": this is a reading the M7 divergence-rate checkup monitors —
  L3 self-weights are currently empty, so there is no "his own voice" to override the muscle's identity alignment; identity belongs to the [GROW]area, and IF-FOR coercion is forbidden.
  Once L3 grows its own weights, this divergence will be replaced by his own judgment (see the "Teaching and Genuine Learning Verification Report", insight P1).
- Dream drafts are the current run's state; after the bridge process restarts, `HIM.dreams` is empty (dreams remain in the raw stream and can be rebuilt 1:1, but are not re-fed into the running mirror).
  Triggering "sleep" once during a demo reproduces it; this is existing design, not a defect of this change.
