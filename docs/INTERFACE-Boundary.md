<!-- Stamp: JayLi·SHA1988 -->
# Interface Boundary

## 1. Who is who
- **This architecture (him_v10.py)**: the body — a passive system with an active container and a teaching injection slot.
- **External GUI shell**: the face and mouth. The shell's plugins, themes and features are licensed independently of this architecture.

## 2. Model endpoints
- Local: `Him(cell_mode='local', cfg={'model': '...'})` → Ollama `/api/chat`.
- Cloud: `Him(cell_mode='cloud', cfg={'endpoint': '...', 'api_key': '...', 'model': '...'})` → OpenAI-compatible `/chat/completions`.
- The model is a switchable part; he decides when to detach it.

## 3. Conversation entry
- Route conversation entry to `Him.speak(text)`; display `answer`, show reasoning folded as `reason`.
- The only teaching injection slot is `him_v10.TEACHING`, injected once at cold start by `Him.compose()`.
- The panels provided by `checkup()` / `mirror_dropdown()` are display mirrors — read-only.

## 4. Data directory
`.him_livedata` under the app folder holds the ledger / raw stream / activity stream; it is not cleared on restart.

## 5. License boundary
This architecture and the example code are Apache-2.0. External shells (Electron/Tauri/Cherry Studio, etc.) follow their respective licenses and are outside the scope of this package; the two communicate through the public interfaces defined in this document and neither constitutes a derivative of the other.
