# Hupesi TTS — Desktop + Web UI

React 19 + Vite + Tailwind CSS + Radix UI. Python FastAPI serves the built
`dist/` folder at `/`; the desktop app uses PyWebView. There is one rendered
application name: **Hupesi TTS**.

## Run

```bash
npm ci
npm run dev       # Vite on port 1420; backend on port 8001
npm run build     # typecheck + Vite build -> dist/
npm test
npm run check
npm run typecheck
```

For `npm run dev`, start `uv run vieneu-stream` from the repository root, or
`uv run python -m apps.desktop_app`. `VITE_API_URL` sets the API address;
default `http://127.0.0.1:8001`. See [.env.example](.env.example).

## What users see

- **Text to Speech:** editor, emotion + pause helpers, pronunciation dictionary,
  language + voice + speed, advanced options, subtitles, stable output,
  generate, player, WAV/MP3/SRT export, history.
- **Conversation:** multi-speaker scripts, voices, speed, output, history.
- **Read File, Dubbing:** PDF / Word / TXT reading; SRT / VTT dubbing; adjusted
  subtitles; audio + output controls.
- **Batch:** `[P1]`, `[P2]`, `[P3]` sections; per-section + combined output.
- **Voice Cloning:** microphone or MP3 / WAV / M4A; permission + rights
  confirmation; preview; save + reuse + delete; AI disclosure remains required.
- **Pronunciation Dictionary:** readings, CSV import/export, paging, sample.
- **History:** saved audio, WAV/MP3/SRT re-download, replay, reveal + delete;
  local disk persistence; size + cleanup.
- **Settings:** active model + downloads, GPU, voice + playback + saving,
  dictionary + server + remote access + updates; light + dark.
- **About & Credits:** Hupesi TTS, Festus Mutuku, VieNeu-TTS, Supertonic 3,
  Kokoro-82M, licenses, usage warnings, source + contact links.

## Branding + copy rules

Use **Hupesi TTS**, never another product name. Keep labels short + actions
clear; show detail in adjacent help + docs. Do not claim tests, models, languages,
performance, privacy, licensing, or releases unless verified. Keep required
third-party attribution + license notices. Rendered + packaged docs live in
[README.md](../../README.md), [NOTICE](../../NOTICE), and
[THIRD-PARTY-NOTICES.md](../../THIRD-PARTY-NOTICES.md).

## Origin + license

Apache-2.0. Originally scaffolded from
[create-tauri-react](https://github.com/MrLightful/create-tauri-react); Tauri
was removed in favor of PyWebView. See [LICENSE](LICENSE), [NOTICE](../../NOTICE),
and [apps/terms.py](../../apps/terms.py) for attribution + terms.
