<!-- Stamp: JayLi·SHA1988 -->
# Him — Windows exe delivery notes

> Upgraded from "desktop shortcut pointing to a `.bat` named 'Launch Him'" to a **proper Windows installer + production-grade exe + automatically created desktop shortcut**.
> Version v1.2.4 · packaged 2026-12-19 · verified end-to-end on a real machine.

---

## 1. Deliverables

| File | Description |
|---|---|
| `Him-1.2.4-win-x64.exe` | **NSIS installer (154 MB)**; double-click to install, automatically creates desktop/Start-menu shortcuts |
| `build/release/Him-1.2.4-win-x64.exe` | Same-source build output (with blockmap, usable by an update feed) |
| `build/release/win-unpacked/Him.exe` | Portable build (238 MB), runs directly, no registry writes |

A proper shortcut **`Him.lnk`** has been created on the desktop, pointing at the installed `Him.exe` (with product icon).
The old `Launch Him.lnk` (pointing at the bat) and the desktop `START-HIM.bat` were removed; backups are in `_legacy-launcher-backup/`.

---

## 2. User experience: double-click runs the whole chain (not an empty walkie-talkie shell)

The shell's provider is preset to `http://127.0.0.1:11436/v1` (the body bridge). Previously, if the bridge was not running when the shell was double-clicked, it was a dead shell.
Now **the exe main process starts the body bridge automatically**:

```
Double-click desktop "Him"
   └→ main process ensureBodyBridge() (mechanical wiring, not a behavioral decision)
        ├→ probe 127.0.0.1:11436 /health
        ├→ already online: reuse, do not start twice
        └→ offline: spawn <install-dir>/resources/him_bridge.py --port 11436
             └→ body him_v10.py (passive system, locked local)
   (on window close / exit, the bridge child process is killed — no zombies)
```

**Key properties (respecting the architecture boundary)**:
- This is **mechanical wiring**: probe → start → reclaim; no IF-FOR behavioral rule about "how to handle a signal".
- It does not touch engine / memory / system injection — the passive/active boundary is unchanged.
- The body scripts (`him_bridge.py` + `him_v10.py`) ship with the installer under `resources/`, alongside the main process; Python loads him_v10 from the script directory automatically.

---

## 3. Meta-cell muscle: cloud (strong) / local (weak) / offline (safe default) — pick one

The body's L3 self-weights are empty, so an external "muscle" is needed for real answers. Three modes, pluggable:

| Mode | Configuration | Behavior |
|---|---|---|
| **Cloud muscle** (recommended) | Set user-level env vars `HIM_CLOUD_KEY` / `HIM_CLOUD_ENDPOINT` / `HIM_CLOUD_MODEL` | Bridge uses `CellCloud`, real answers, not a stub |
| Local muscle (Ollama) | Leave cloud KEY unset, run Ollama locally | Bridge uses `--ollama` for the local model |
| Offline stub (safe default) | Set nothing | Returns a degraded assembled answer, reported honestly as `stub=true` |

**The KEY is never written to disk**: read only from environment variables; a full scan of source/config/docs/installer finds no KEY.
Set the user-level environment variables once (restart the exe to take effect):
```
HIM_CLOUD_KEY=<your-key>
HIM_CLOUD_ENDPOINT=http://<your-cloud-endpoint>:8080/v1/chat/completions
HIM_CLOUD_MODEL=<your-model-name>
```

**Naming red line**: the body = our AI (him_v10 mechanism); cloud/local models = meta-cell muscles (pluggable), never called the body. In the GUI the provider shows "Him · body access" and the model shows "Meta-cell muscle · cloud <model> · pluggable".

---

## 4. Real-machine verification evidence (all measured, not on paper)

Under the **formal install path** `C:\Users\Administrator\AppData\Local\Programs\openbuddy\`, the installed exe was verified end-to-end:

1. GUI loads from `file:///.../Programs/openbuddy/resources/app.asar/dist/index.html`, title "Him" v1.2.4, WorkBuddy-style sidebar (Experts · Skills · Connectors / Automation / Library / Projects / Discover) fully rendered.
2. **Bridge auto-start**: port 11436 listening True, process command line = `"C:\Program Files\Python310\python.exe" ...\openbuddy\resources\him_bridge.py --port 11436` (confirmed from the install directory).
3. **Real conversation**: POST `/v1/chat/completions` returns a body answer, `stub`/`cell_mode` reported honestly.
4. **Exit reclaim**: after closing the GUI the bridge process is killed, port 11436 released, no zombies.
5. **Installer integrity**: registry uninstall entry "Him 1.2.4", desktop `Him.lnk` + Start-menu item, body scripts shipped with the package.
6. **Regression**: main exam 97/0, guardrail loop 55/0, X/Y repository discipline 4/4 — all green.

---

## 5. Optional polish before release (non-blocking)

- **Code signing**: no signing certificate at present, so the installer shows "unknown publisher". For a GitHub Release, an EV certificate is recommended (add `certificateFile`/`sign` to electron-builder).
- **Update feed**: the exe shows a non-fatal `update_feed_http_400` warning on first launch (update feed unreachable); configurable via `OPENBUDDY_UPDATE_FEED` or disabled, does not affect the body.
- **Ledger persistence**: the bridge data directory defaults to a temporary directory (fresh ledger each start). To keep cross-session growth, set `HIM_BRIDGE_DATA=<fixed-dir>`.
- **Portable build**: the whole `release/win-unpacked/` directory can be zipped for users who do not want to install.

---

## 6. Changed files and rollback

All changes are backed up (`.himbaksrc` / `.himbaksrc2` / `package.json.himbaksrc`) for one-step rollback:
- `apps/desktop/src/main/index.ts` — added `ensureBodyBridge()` / `stopBodyBridge()` (mechanical wiring)
- `electron-builder.yml` — added `extraResources` (body scripts shipped)
- `package.json` — added `author` metadata
- Rebuild: `node apps/desktop/scripts/build-electron.mjs`
- Repackage: `npx electron-builder --win nsis --publish never` (with a domestic mirror)
