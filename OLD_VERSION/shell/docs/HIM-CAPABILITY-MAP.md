<!-- Stamp: JayLi·SHA1988 -->
# Shell capability availability (with Him body)

> This table lists which shell features are available when the shell is connected to the Him body, and how to use them.
> The shell is an MIT-licensed OpenBuddy derivative; the body is Apache-2.0.

## Available features

| Shell feature | Status with Him body | How to use |
| :--- | :--- | :--- |
| Chat / streaming / Markdown | Available | Set the custom provider Base URL to the body bridge; type normally. |
| Tool approval & tiered authorization | Available | Approve tool calls in the shell as usual. |
| Office tools (docx/xlsx/pptx) | Available | Invoke from the shell; outputs are produced by the shell. |
| File preview / checkpoints / restore | Available | Display and artifact layer; use shell UI. |
| Session list / fork / retry / compact | Available | Shell-side state; use shell UI. |
| MCP / connectors | Available | Import from Claude/Cursor/VSCode config; external tools attach through the bridge. |
| Model providers / BYOK / local models | Available | Choose cloud or local; the model is a switchable part. |
| Automation (daily/weekly/monthly/hourly) | Available | Set parameters in the shell. |
| Backup / JSONL import-export / diagnostics | Available | Maintenance layer; use shell UI. |
| Mobile pairing | Available | Another entry to the conversation channel. |
| Render-UI (AI2UI cards) | Available | Read-only display. |
| App / skill recommendations | Available | Read-only suggestion cards. |

## Configuration

- Bridge Base URL: `http://127.0.0.1:11436/v1`
- Model ID shown to the shell: `him`
- Cloud muscle: set `HIM_CLOUD_*` environment variables; the key is never written to disk.

## Notes

- The model shown is always `him` (the body); the cloud or local model runs behind the bridge as a muscle.
- The body's ledger and raw stream are the source of truth; shell-side session state is for display.
- Offline stub mode works without any model, for connectivity checks.
