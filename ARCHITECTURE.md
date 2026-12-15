# E.M.M.A. — Architecture (proposed, pending approval)

## Overview
One local Python backend owns everything that touches hardware (microphone, speakers, files, apps). The HUD in the browser only displays state and sends commands. The model is behind a swappable interface.

```mermaid
flowchart LR
  subgraph Browser
    UI[HUD index.html]
  end
  subgraph "Python backend (FastAPI, 127.0.0.1)"
    WS[WebSocket + REST]
    ORCH[Orchestrator]
    LLM[LLM client]
    MEM[Memory - SQLite]
    VOICE[Voice: wake word, STT, TTS]
    TOOLS[Tool registry + approvals]
  end
  LMS[LM Studio :1234/v1]
  UI <-->|JSON events| WS
  WS --> ORCH
  ORCH --> LLM --> LMS
  ORCH --> MEM
  ORCH --> TOOLS
  VOICE <--> ORCH
  TOOLS --> WIN[Windows: apps, files, system info]
```

## Components and choices
| Part | Choice | Why |
|---|---|---|
| Frontend | Existing `index.html`, served by the backend | Preserved. Already has hooks: `window.JARVIS.onUserMessage`, `.say`, `.setListening` |
| Backend | Python + FastAPI + uvicorn | Matches your Python skills. One WebSocket for live state, REST for the rest |
| Model | LM Studio local server, OpenAI-compatible API at `http://localhost:1234/v1` | Already installed. Same code works with Ollama or llama.cpp server |
| Model switching | `config/models.yaml` (base URL, model name, settings) | Change a name, no code change |
| Memory | SQLite (Python standard library), FTS5 text search | Local, no server. Embeddings later only if needed |
| Speech-to-text | faster-whisper, `base.en` or `small.en`, int8, **CPU** | Fast on CPU. Leaves the GPU to the LLM |
| Text-to-speech | Piper | Local, fast on CPU. Fallback: Windows built-in voices |
| Wake word | openWakeWord (added last) | Fallback: click the core to talk |
| Windows control | Plain Python (`subprocess`, `pathlib`, `psutil`) behind an allowlist | No open shell |
| Documents | `pypdf` first; OCR only if needed | Light |
| Web research | Decide in Phase 7 (search library vs Playwright) | Playwright is heavy; not needed until then |

## Events between HUD and backend (draft)
Browser → backend: `user_message {text}`, `listen_toggle`, `approval {id, allow}`
Backend → browser: `state {idle|listening|processing|speaking}`, `token {text}` (streamed reply), `transcript {role, text}`, `audio_level {0..1}`, `approval_request {id, action, detail}`, `log {level, text}`

Mapping to the existing frontend: `onUserMessage` becomes a WebSocket send, `say` is called as tokens arrive, `setListening` follows `state` events. The audio level can drive the existing waveform.

## Frontend: what exists and what is missing
Exists: boot screen, reactor core, map, graph, DNA panel, gauges, log, command bar, speaking/listening animation, and the hook object `window.JARVIS`.
Missing for a working assistant:
1. WebSocket client and streaming text (today it waits for one reply)
2. A "processing" state coming from the backend
3. Real data in panels (gauges, log, power grid, data stream are random demo values)
4. An approval dialog for risky actions (additive change, needs approval)
5. Offline fonts. The page loads Google Fonts, which fails offline
6. Name still reads "J.A.R.V.I.S", with "Chennai" hardcoded (cosmetic, needs approval)

## Security model
- Backend listens on `127.0.0.1` only, and checks the page origin.
- No tool runs arbitrary shell commands. Each tool is a small named function with checked arguments.
- Risk levels: **read** (auto), **write** (approval), **delete or overwrite** (approval with typed confirmation).
- File tools are limited to folders listed in `config/allowed_paths`. App launching is limited to a list.
- Every tool call is written to an audit log.
- Memory can be viewed and deleted by the user.
- The model never executes anything. It proposes a tool call, and code validates it.

## Planned repo layout
```
E.M.M.A/
  frontend/index.html
  backend/        (app, llm, memory, voice, tools)
  config/         (models.yaml, allowed_paths)
  docs/
  PROJECT_PLAN.md  ARCHITECTURE.md  TASK_TRACKER.md  CHANGELOG.md  PROJECT_STATE.md
```

## Open-source review
Verified today from project pages unless marked.
| Project | Verdict | Reason |
|---|---|---|
| LM Studio | **Use** | Already installed. OpenAI-compatible server (chat, models, embeddings). Needs the app running |
| faster-whisper | **Use** | MIT. CPU int8 supported. Benchmark: small model, 8 threads on a new i7, about 1m42s for a 13-minute clip. Your i5-8300H is slower, so use `base.en` first |
| Piper (OHF-Voice/piper1-gpl) | **Use, with care** | Local TTS, active releases. Licence is GPL (repo name; confirm in its LICENSING.md). Fine for personal use. The project says it is looking for maintainers, so keep a fallback voice |
| openWakeWord | **Use later** | Apache-2.0 code, but pre-trained models are non-commercial (fine for personal use). English only. Has a ready "hey jarvis" word. "Hey Emma" needs custom training. No browser version, so the backend must own the microphone |
| SQLite | **Use** | Standard library (from general knowledge, not rechecked) |
| FastAPI | **Use** | Standard Python web framework (from general knowledge, not rechecked) |
| Playwright | **Maybe, Phase 7** | Not needed before then; large browser download (from general knowledge) |
| OpenJarvis (Stanford) | **Study, do not adopt** | Apache-2.0, local-first research framework. Its page calls itself "a first step". It brings its own agents, UI and design, which fights "preserve the frontend" and "model independent" |
| Open Interpreter | **Do not use** | The main project is now a Rust coding agent based on Codex. It runs commands, which conflicts with our security rule. A 2–3 GB model is too weak for it |
| Leon | **Do not use** | MIT, but the 2.0 rewrite is still alpha with its own web app, and needs Node 24+. It would replace our frontend |

## Decisions still needed
See `PROJECT_STATE.md`.
