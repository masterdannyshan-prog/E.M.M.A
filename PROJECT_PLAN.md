# E.M.M.A. — Project Plan

A local-first personal AI assistant for Windows, inspired by J.A.R.V.I.S. Voice and text, with an existing HUD frontend.

## Goal
Talk or type to E.M.M.A. on a Windows laptop. It answers with a local model, remembers things, and performs a small set of approved computer tasks. It works offline except for web research.

## Principles
1. **Local first.** Model, memory, voice and computer control run on the laptop.
2. **Reuse over rebuild.** Use proven libraries. Do not adopt whole frameworks that take over the design.
3. **Preserve the frontend.** `index.html` is the starting point. Changes are additive and need approval.
4. **Model independent.** Switching models is a config change, not a rewrite.
5. **Safe by default.** No unrestricted shell, file or system access. Risky actions need approval.
6. **Small steps.** One task per session. Reliability beats speed.

## Hardware (the main constraint)
i5-8300H (4 cores), 16 GB RAM, GTX 1050 4 GB, Windows, LM Studio with a 2–3 GB GGUF model.
- The GPU has 4 GB. The LLM gets it. Speech recognition runs on CPU so the two do not fight over VRAM.
- Voice means four jobs at once (wake word, speech-to-text, LLM, text-to-speech). Voice is the riskiest phase. Benchmark early.
- A 2–3 GB model is weak at tool use. Tools are designed so code validates and the model only proposes.

## Roadmap (flexible)
| Phase | Days | Outcome |
|---|---|---|
| 1 Foundation | 1–10 | Plan, architecture, environment check, frontend in repo |
| 2 AI brain | 11–25 | FastAPI backend, LM Studio chat, model switching, frontend connected |
| 3 Voice | 26–45 | Speech-to-text, text-to-speech, listening/speaking states, wake word |
| 4 Memory | 46–60 | SQLite history, saved facts, retrieval |
| 5 Computer control | 61–75 | Open apps/files, folder ops, system info, approval flow |
| 6 Vision and knowledge | 76–90 | PDFs, documents, screenshots |
| 7 Internet and workflows | 91–105 | Web research, reminders, tasks, daily summary |
| 8 Final integration | 106–120 | Bug fixes, offline test, installer and startup script |

Adjustments from Day 1 review:
- Day 8 (Phase 1): a hardware benchmark of the model, speech-to-text and text-to-speech together, before Phase 3 depends on it.
- Phase 3 is the schedule risk. If voice runs too slowly, fall back to push-to-talk (click the core) and add the wake word last.
- Phase 6 vision depends on whether the chosen model supports images. A small text-only model will not. Decide at Day 76.

## Out of scope
Cloud accounts, paid APIs, unrestricted automation, multi-user support, mobile.

## Definition of done (Day 120)
- Starts with one command or shortcut.
- Chat and voice work with the local model, fully offline.
- Remembers facts across restarts.
- Opens approved apps and files, and asks before anything risky.
- Answers questions about a supplied PDF.
- Setup and troubleshooting are documented.
