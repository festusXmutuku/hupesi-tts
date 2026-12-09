<div align="center">

<img src="assets/brand/hupesi-tts-logo.png" width="104" alt="Hupesi TTS logo">

# Hupesi TTS

**Simple, detailed, offline text-to-speech.**
Natural voices · permitted voice cloning · podcasts · dubbing · batch · API

No account · Your text + created voices stay on your machine · No Internet
needed after install with the bundled model + no optional downloads

[![Latest release](https://img.shields.io/github/v/release/festusXmutuku/hupesi-tts?label=release&color=0f766e)](https://github.com/festusXmutuku/hupesi-tts/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/festusXmutuku/hupesi-tts/total?label=downloads&color=0f766e)](https://github.com/festusXmutuku/hupesi-tts/releases)
![Windows · Linux · macOS](https://img.shields.io/badge/Windows%20%C2%B7%20Linux%20%C2%B7%20macOS-334155)
![Runs offline](https://img.shields.io/badge/runs-offline-16a34a)
![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-64748b)

[Main README](README.md) · [Features](#features) · [Download](#download) ·
[API](#api-for-other-apps) · [Privacy](#privacy--network) ·
[License](#license--credits) · [Contact](#contact--support)

Developed + maintained by **Festus Mutuku** ·
[github.com/festusXmutuku/hupesi-tts](https://github.com/festusXmutuku/hupesi-tts)

</div>

---

## 30 seconds

1. **Download** the file for your computer from
   [Releases](https://github.com/festusXmutuku/hupesi-tts/releases/latest).
2. **Install + open Hupesi TTS.** Accept the terms on first launch. Allow
   Windows/macOS security prompts only if you trust the official Releases page.
3. **Choose** a model, language, voice, speed, and output format.
4. **Type or paste** text. Add emotion, pause, cloning, subtitles, or batch
   instructions only when needed.
5. **Generate speech.** Preview + export **WAV / MP3 / SRT**; saved work stays
   in **History** on your machine.

---

## Download

Current documented version: **1.0.6**. Pick the matching official release asset;
do not rename a `.dmg`, `.deb`, or `.exe` unless your installer instructions say
so.

| Computer | Release asset | Requirements |
|---|---|---|
| Windows 10/11 64-bit | `Hupesi-TTS-v1.0.6-win-x86_64.exe` (~367 MB) | 4 CPU cores; 8 GB RAM; 3 GB disk; optional NVIDIA |
| Linux 64-bit: Ubuntu / Debian / Mint / Debian-based | `Hupesi-TTS-v1.0.6-amd64.deb` (~460 MB) | 4 CPU cores; 8 GB RAM; 3 GB disk; optional NVIDIA |
| Apple chip macOS 14+: M1 / M2 / M3 / arm64 | `Hupesi-TTS-v1.0.6-macos-arm64.dmg` (~428 MB) | 4 CPU cores; 8 GB RAM; 3 GB disk; CPU |
| Intel macOS 13+ | `Hupesi-TTS-v1.0.6-macos-x86_64.dmg` (~443 MB) | 4 CPU cores; 8 GB RAM; 3 GB disk; CPU |
| Recommended | matching asset above | 6+ cores; 16+ GB RAM; 5 GB disk; NVIDIA only for supported CPU models + GPU support |

### Windows

```powershell
# After downloading Hupesi-TTS-v1.0.6-win-x86_64.exe
.\Hupesi-TTS-v1.0.6-win-x86_64.exe
```

- No administrator rights are required for the normal install.
- Open **Hupesi TTS** from Desktop / Start.
- **Windows protected your PC:** click **More info → Run anyway** only for the
  official unsigned download. Otherwise install a trusted signed build.
- Downloaded file **Unblock:** right-click `.exe` → **Properties** → **Unblock**.
- **Smart App Control:** unsigned apps may be blocked; do not disable it unless
  you accept removing Windows protection. Another machine / trusted build is
  safer. **Unblock** / **Run anyway** may not help.
- Uninstall: **Settings → Apps → Hupesi TTS → Uninstall**.
- App opens in browser if **Microsoft Edge WebView2 Runtime** is missing. Install
  free WebView2 from Microsoft or keep using browser mode; Windows 11 + recent
  Edge installations often already have it.

### Linux

```bash
sudo apt install ./Hupesi-TTS-v1.0.6-amd64.deb
hupesi-tts
# remove: sudo apt remove hupesi-tts
```

Open **Hupesi TTS** from the app menu or run `hupesi-tts`. The app prints the
address `http://127.0.0.1:8001`; open it while the terminal stays open. Close
the app terminal or press `Ctrl+C`. Packages include `HUONG-DAN.txt`.

### macOS

1. Open the `.dmg`; drag **Hupesi TTS** into **Applications**.
2. On first launch, allow in **System Settings → Privacy & Security → Open
   Anyway** if macOS says the developer cannot be verified. Use **Open Anyway**
   only for an app you trust.
3. **Chip check:** **About This Mac → Chip** `Apple …` = `arm64`; **Processor**
   `Intel` = `x86_64`.
4. Quit with `Cmd+Q`. Requirements: macOS 14 Sonoma (Apple) / macOS 13
   (Intel); later versions are supported when the matching release says so.

---

## Features

### Speak + edit

- **Multiple languages.** Kokoro (default) and Supertonic 3 (30 languages); choose in **Settings → Models** or via API language codes. Language choice affects pronunciation; it does **not** translate text.
- **Built-in voices**, voice preview, startup voice, speed `0.75x–1.50x`.
- **WAV + MP3**; output sample rate depends on model: Supertonic 3 44.1 kHz, Kokoro 24 kHz. Never assume a fixed rate; read `/health` or the WAV header.
- **Clean up:** remove extra spaces + bullets + accidental line breaks where possible.
- **Pauses:** `[pause 1s]`, `[pause 2s]`, etc. in text.

### Emotion + pauses (model-dependent)

**Pauses, all models:** `[pause 1s]`, `[pause 2s]`, `[pause 500ms]`, up to 10 seconds per tag.

**Model-specific emotion:**

- Supertonic 3: `<laugh>`, `<breath>`, `<sigh>` (and compatible bracket tags as documented in the app).
- Kokoro: no emotion tags.

### Voice cloning

Voice cloning is not provided by the currently installed models (Kokoro and Supertonic). Use built-in preset voices instead.

### Conversation + reading + batch

- **Conversation / podcast:** one voice per character; scripts `[Speaker]: line`; turns are merged into one audio output.
- **Read File:** PDF, Word `.docx`, TXT; text is editable before generation.
- **Dubbing:** `.srt` / `.vtt`; speech at timestamps; output WAV/MP3 + adjusted SRT when timing changes.
- **Subtitles:** sentence-level `.srt` for video editing.
- **Batch:** multiple lines/files in one run.  audio + subtitle basename for editing software.
- **Batch:** `[P1]`, `[P2]`, `[P3]`; output one audio per section or combined;
  upload TXT; download one or `.zip`. Keep sections small enough to recover
  without redoing everything.
- **History:** generated audio + subtitles + re-download + replay + reveal +
  delete + disk usage; nothing is deleted automatically. Clean it when large.

### Models + speed

| Model | When to use | Details |
|---|---|---|
| **Supertonic 3** | Multilingual voices (CPU) | 44.1 kHz; 30 languages; 10 built-in voices; no cloning. |
| **Kokoro (CPU)** | Multilingual voices (CPU) | 24 kHz; default model; additional language packs may be available in-app. |
| **Kokoro (GPU, NVIDIA)** | Faster Kokoro on supported NVIDIA | Requires compatible CUDA/GPU setup in-app. |

See **Settings → Models** for exact download sizes, availability, and supported languages.

---

## API for other apps

While open, **Hupesi TTS** serves `http://127.0.0.1:8001` (alias `localhost`).
| Method | Path | Purpose |
|---|---|---|
| `GET` | `/health` | Status, model, device, sample rate, languages, capabilities |
| `GET` | `/voices` | Built-in voice IDs |
| `GET` / `POST` | `/stream` | Real-time chunked WAV |
| `POST` | `/api/tts/generate` | Complete WAV/MP3 |
| `POST` | `/api/tts/generate-with-subtitles` | Audio + `.srt` |
| `POST` | `/api/tts/conversation` | Multi-speaker dialogue |
| `GET` | `/hupesi-tts.md` | Agent guide |
| `GET` | `/docs` | Swagger UI |
| `GET` | `/openapi.json` | OpenAPI schema |

Check `/docs` for exact request/response schemas. Do not hardcode sample rate; read `/health` or the WAV header. In production, secure the API appropriately (network, keys) before exposing it beyond trusted machines.

### Headless Linux + Docker

**Headless source checkout** (`git`, `uv`; Node 20+ for web UI; Ubuntu 22.04/24.04):

```bash
git clone https://github.com/festusXmutuku/hupesi-tts.git
cd hupesi-tts
uv sync                              # CPU
# uv sync --group gpu-app            # supported NVIDIA
cd app-desktop/hupesi-tts-app
npm ci && npm run build
cd ../..
uv run vieneu-stream                 # port 8001; no app window
```

First run may download model files to the local cache (see Settings → Models for sizes).
Supported NVIDIA requires driver + CUDA setup. `GET` `/health`. Remote access
file `~/HupesiTTS/remote-access.json`; enable `enabled`, retain generated key;
restart. **Never print real `api_key`.** SSH tunnel `ssh -L
8001:127.0.0.1:8001 user@<server-ip>`; no key inside tunnel; web UI remains
local-side unless remote access enabled. **Start on boot** can use a systemd
user service with `WorkingDirectory`, `ExecStart=$(command -v uv) run
--no-sync vieneu-stream`, `Restart=on-failure`, `multi-user`/`default.target`;
restart + journal + `loginctl enable-linger`. Replace `ExecStart` + `WorkingDir`
with verified paths. Docker uses verified syntax in original project; simplest:

```bash
git clone https://github.com/festusXmutuku/hupesi-tts.git
cd hupesi-tts
C="docker compose -f packaging/docker/compose.yaml"
$C up -d --build
$C logs -f
$C ps
$C restart
$C down                  # keeps data; adding -v DELETES hupesi-data
```

- Docker Engine on Linux + compose; **host network; not Docker Desktop
  Windows/macOS**. On server open `127.0.0.1:8001`, or SSH tunnel; public HTTPS
  + key only on trusted setup. Container restart `unless-stopped`.
- `hupesi-data:/data`; first run downloads; persistent history + settings + key
  + dictionary + cloned voices; rebuild/remove container does not erase volume;
  **adding `-v` after `down` erases it**. `/data/HupesiTTS/remote-access.json`.
- `PORT`, GPU `packaging/docker/compose.gpu.yaml`, NVIDIA Container Toolkit +
  driver; `git pull && $C up -d --build` update; `git pull` + `uv sync` +
  rebuild + restart source updates. Preserve `.env` + `hupesi-data`; never
  commit secrets.

---

## Privacy + network

- **Local storage:** text + generated audio + subtitles + cloned voices + rights
  declarations + dictionary + settings + history + accepted-terms marker +
  update/setup caches. No account + no author telemetry + no ads + no cloud
  submission. Optional remote access sends content only between permitted
  callers + your local server; enable only on trusted networks.
- **Where data lives:** Windows `%LOCALAPPDATA%\HupesiTTS\`; Linux
  `~/HupesiTTS/`; macOS `~/Library/Application Support/Hupesi TTS/`. On
  Windows, `models` + `addons` + `gpu_venv` + cloned voices live next to app;
  `addons` + `gpu_venv` are removed on uninstall. Linux + macOS keep `models` +
  `addons` + `gpu_venv` + cloned voices in the data folder. Check **Settings**
  for actual paths. History + dictionary + remote access + server + saving + UI
  + terms + update files are created as needed.
- **Internet is used only when needed:** missing model + explicit download;
  Kokoro phonemizer + optional Japanese/Chinese; GPU support; explicitly opened
  links; **optional update check**. Update checks are **off**; manual check can
  contact GitHub. Content + audio + machine details are not included; external
  servers can see IP + `hupesi-tts/<version>`. Official model downloads use
  Hugging Face + PyPI + `releases.astral.sh` + GitHub releases where documented.
- **Remove data:** close app; use History + voice deletion; remove listed
  folders + app-local `models` + `addons` + `gpu_venv` as appropriate; check
  **Uninstall** vs data retention. Keep backups only if intentional. Full
  details: [PRIVACY.md](PRIVACY.md). **Generated audio includes an
  `AI-generated` note in metadata; do not remove it. Publicly released voice
  imitation requires clear AI disclosure.**
- **Remote access note:** LAN HTTP key protects API key users, not encryption;
  protect trusted network + key.

---

## Responsible use + output rights

- Only clone **own voice** or voice with permission; match permitted purpose +
  scope; no impersonation, fraud, spoof calls, fake celebrity/official/business
  voices, scams, soliciting money, defamation, insults, harassment, harmful
  misinformation, bypassing voice authentication, harmful pornographic/violent
  content, unlawful use, or misleading content.
- **Content copyright:** only read text you own, have permission to use, or
  public-domain / no-longer-protected material. Do not make commercial or
  non-commercial unauthorized copies. You retain responsibility + output rights
  subject to source + model licenses.
- **Disclose AI:** generated speech must not pretend to be human; publicly released imitation of a real person + generated voice must clearly say **This voice was generated by AI**. Keep metadata `AI-generated` label.
- **Model restrictions:** Supertonic 3 OpenRAIL-M; Kokoro Apache-2.0 + optional GPL phonemizer components. Follow model license terms. **No warranty**; authors of Hupesi TTS and included models are not liable where law permits.
- Full terms: [DIEU-KHOAN.md](DIEU-KHOAN.md); app itself does not verify identity or ownership.

---

## Troubleshooting

| Problem | What to check |
|---|---|
| **No speech / connection error** | Backend `http://127.0.0.1:8001` + key + `GET /health`; read actual error; retry **Retry connection**; wait model; restart; correct `VITE_API_URL`; no port conflict |
| **Model not ready / greyed out / download failed** | disk + Internet + Hugging Face/PyPI blocks + antivirus + `LICENSE`; retry Download; partial files resume; don’t paste keys |
| **No internet** | bundled INT8 works offline after install; optional FP32 + models + updates + cloned-voice downloads don’t; Kokoro needs model + phonemizer |
| **No voice** | `GET /voices`; model ready; exact `voice_id`; check model/language compatibility; reselect voice |
| **Unsupported language** | Check active model `languages` via `/health`; choose a matching model; language does not translate text; unsupported requests are rejected |
| **Emotion/pause wrong** | correct tag + model support; pause max `10s`; remove incompatible Kokoro emotion; stable output regeneration caveats |
| **Word pronunciation** | Use pronunciation tools where available; behavior varies by model/language |
| **Cloning failed** | sample `3–8s`, clear single speaker, no background; MP3/WAV/M4A; rights checkbox; permission + purpose + scope; inspect model support + disk |
| **Subtitles/dubbing** | `.srt` / `.vtt`; timestamps; formatting removed; inspect adjusted `.srt`; shorter + slower; output slot behavior |
| **Port 8001 busy** | stop other Hupesi TTS; choose Server port; restart |
| **LAN 401 / 403 / 404** | 401 key; 403 feature off; 404 not public endpoint; check remote + restart + firewall + API key + `X-API-Key` + `/docs` + `/health` |
| **Windows warnings** | official unsigned release + SmartScreen + Smart App Control + **Unblock** + WebView2; don’t disable security blindly |
| **macOS warnings** | official app + **Open Anyway** + matching arm64/x86_64 + macOS version; see [Responsible use](#responsible-use--output-rights) for AI disclosure, not for security |

Full logs contain no real secrets; replace keys + personal text in bug reports.
**Security vulnerabilities:** [SECURITY.md](SECURITY.md), not public issues.
**Bugs:** `.github/ISSUE_TEMPLATE/bug_report` + `CONTRIBUTING`. Include OS,
version, active model, reproducible steps + sanitized output; not voice samples
without permission.

---

## Development + packaging

```bash
uv sync --group desktop --group dev
cd app-desktop/hupesi-tts-app && npm ci && npm run build && cd ../..
uv run python -m apps.desktop_app
```

- Source `apps/` + `src/vieneu` + `src/vieneu_utils`; React
  `app-desktop/hupesi-tts-app`; `docs/`; `scripts/`; `packaging/`; `tests/`.
- **Python + UI tests:** `uv run pytest`; `npm test`, `npm run check`,
  `npm run typecheck`, `npm run build`. **CI / packaging:** `scripts/build_*`,
  `scripts/make_installer`, `scripts/make_source_zip`, Windows `.bat`, Inno,
  `.deb`, `.dmg`, PyInstaller. Details [CONTRIBUTING](CONTRIBUTING.md).
- **Hupesi TTS only.** Preserve third-party copyright + `Apache-2.0`, `MIT`,
  `OpenRAIL-M`, `GPL-3.0`, `LGPL`, `CC0-1.0`, model + `NOTICE`, `LICENSE`,
  `THIRD-PARTY-NOTICES`, generated add-on + bundled `apps/_kokoro_torch`
  `LICENSE`. No unrelated assets, prompts, services, accounts, keys, or repo
  content.

---

## License + credits

**Hupesi TTS** © **Festus Mutuku**. **Apache License 2.0.** App + source remain independent; no official product claims for third-party model authors. Full text [LICENSE](LICENSE), modifications + attribution [NOTICE], third-party details [THIRD-PARTY-NOTICES.md], and licenses downloaded with optional models/packages.
- **Supertonic / Supertonic 3** — Supertone Inc.; sample code `MIT`, model
  `OpenRAIL-M`; [source](https://github.com/supertone-oss-archive/supertonic); [model](https://huggingface.co/supertone-oss-archive/supertonic-3); [sample code license](https://github.com/supertone-oss-archive/supertonic/blob/main/LICENSE); [model license](https://huggingface.co/supertone-oss-archive/supertonic-3/blob/main/LICENSE); restrictions including no impersonation without consent + AI disclosure apply.
- **Kokoro-82M** — hexgrad; Apache-2.0; [source](https://github.com/hexgrad/kokoro); [model](https://huggingface.co/hexgrad/Kokoro-82M); [ONNX](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX); `apps/_kokoro_torch` `LICENSE`; optional `phonemizer` `GPL-3.0-or-later`, `espeak-ng` `GPL-3.0`, `misaki`, Japanese + Chinese dictionary + other add-on licenses; **not in installer**; downloaded only on request.
- **Bundled libraries:** `NOTICE` + `THIRD-PARTY-NOTICES`; dynamically linked
  `libsndfile`, `LAME`, `mpg123`, `libsoxr` LGPL details; Python + JS +
  inference + rendering + packaging + fonts + React + Radix + Lucide + Tailwind
  + Inter + Be Vietnam Pro + PyInstaller exception + other MIT/BSD/Apache/PSF/
  MPL/ISC/SIL terms; no notices removed. Kokoro phonemizer GPL details only
  apply when installed.
- **Apache NOTICE:** retain copyright + attribution; mark changed files;
  preserve `NOTICE`, license + relevant `NOTICE` in distribution. Name + logo
  not granted. No private repo content + no secrets.

---

## Contact + support

**Festus Mutuku — Hupesi TTS**

- Phone: **0742231395** / **+254742231395**
- Call: [`tel:+254742231395`](tel:+254742231395)
- GitHub: [@festusXmutuku](https://github.com/festusXmutuku)
- Project: [festusXmutuku/hupesi-tts](https://github.com/festusXmutuku/hupesi-tts)

Open to gigs + contracts + contributions + bug reports + feature suggestions +
documentation + testing + translation + hardening. **For bugs include sanitized
steps; no passwords, keys, callback secrets, personal data, cloned voice without
permission, or private customer content.** **No spam.** Contact details supplied;
reachability is not claimed here. See
[Festus Mutuku profile + contact](https://github.com/festusXmutuku/festusXmutuku/blob/main/CONTACT.md).
Support project = code + tested bug report + reproducible issue + corrected
documentation + shared usage + donation only through verified routes listed in
[`.github/FUNDING.yml`](.github/FUNDING.yml); no payment is promised.
