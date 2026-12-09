<div align="center">

<img src="assets/brand/hupesi-tts-logo.png" width="104" alt="Hupesi TTS logo">

# Hupesi TTS

**Simple, detailed, offline text-to-speech for Vietnamese + 30+ languages.**
Natural voices · permitted voice cloning · podcasts · dubbing · batch · API

No account · Your text + created voices stay on your machine · No Internet
needed after install with the bundled model + no optional downloads

[![Latest release](https://img.shields.io/github/v/release/festusXmutuku/hupesi-tts?label=release&color=0f766e)](https://github.com/festusXmutuku/hupesi-tts/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/festusXmutuku/hupesi-tts/total?label=downloads&color=0f766e)](https://github.com/festusXmutuku/hupesi-tts/releases)
![Windows · Linux · macOS](https://img.shields.io/badge/Windows%20%C2%B7%20Linux%20%C2%B7%20macOS-334155)
![Runs offline](https://img.shields.io/badge/runs-offline-16a34a)
![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-64748b)

[English copy](README.en.md) · [Features](#features) · [Download](#download) ·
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

- **Vietnamese + 30+ languages.** Built-in VieNeu-TTS; optional Supertonic 3 +
  Kokoro. Language choice changes pronunciation; it does **not** translate text.
  Choose **auto-detect** or a supported language. Check `GET /health` / **Models**
  for what the active model supports.
- **Vietnamese-quality voices:** 25 built-in voices; male + female; Northern,
  Central + Southern accents; news, storytelling, conversational, audiobook
  styles. English words inside Vietnamese are read correctly when supported.
- **Built-in + cloned voices**, voice preview, startup voice, speed `0.75x–1.50x`.
- **WAV + MP3**; output sample rate depends on model: VieNeu Turbo 48 kHz,
  VieNeu Nano 24 kHz, Supertonic 3 44.1 kHz, Kokoro 24 kHz. Never assume a
  rate; read `/health` or the WAV header.
- **Clean up:** remove extra spaces + bullets + accidental line breaks without
  destroying formulas such as `1 + 1`. Reading speed changes speech; pauses keep
  their requested duration.

### Emotion + pauses

**Pauses, all models:** `[pause 2s]`, `[nghỉ 2s]`, `[nghỉ 500ms]`, up to 10
seconds per tag. Example: `Phần một. [nghỉ 2s] Phần hai.`

**Model-specific emotion:**

- VieNeu-TTS v3 Turbo Vietnamese: `[cười]`, `[thở dài]`, `[hắng giọng]`.
- Supertonic 3: `<laugh>`, `<breath>`, `<sigh>`; compatible `[laugh]`, `[sigh]`,
  `[lấy hơi]`; `[throat-clear]` is ignored. Conditional model support applies.
- Kokoro: no emotion tags. Supertonic + Kokoro cannot clone voices.

### Pronunciation

**Pronunciation Dictionary** maps abbreviations + names to the reading you want,
e.g. `KTX` → `ký túc xá`, `SGK` → `sách giáo khoa`. It is saved locally + used
for relevant runs. **CSV import/export**, sample file, paging. Vietnamese rules
apply when supported; Kokoro does not use this Vietnamese dictionary.

### Voice cloning

- Record **3–8 seconds**, clear speaker, no background music; or import **MP3,
  WAV, M4A**. Keep at most the permitted sample; inspect **DIEU-KHOAN** for
  exact retained-duration + consent details.
- Confirm **you own the voice or have permission from the voice owner**, have
  rights to the recording, match the permitted purpose + scope, and will not
  impersonate or defraud. Confirmation is **not identity or ownership
  verification**.
- Original audio is not copied into the library. Reusable voice + local rights
  declaration are stored locally. **Delete voice** deletes its local voice +
  declaration; original uploads + your own backups are not deleted. Delete
  reusable voice/data when no longer permitted. Withdrawn permission requires
  stopping unauthorized use + local cleanup.
- Save + reuse + preview + delete. No cloning service on remote author servers;
  when you enable remote access, permitted local machines can call saved voices
  over your LAN API.

### Conversation + reading + batch

- **Conversation / podcast:** one voice per character; scripts `[Speaker]: line`;
  turns are merged into one audio output. Conversation templates are examples,
  not permission to clone real people.
- **Read File:** PDF, Word `.docx`, TXT; text is editable before generation.
- **Dubbing:** `.srt` / `.vtt`; speech at timestamps; formatting tags + optional
  subtitle adjustments; output WAV/MP3 + adjusted SRT when timing changes.
  Lines that cannot fit may speed to `1.5x`; words are not cut. Lower speed or
  shorten lines when output crowds. **Fitting uses silence or shifts later
  lines, then an adjusted subtitle file when needed.**
- **Subtitles:** sentence-level `.srt` for video editing; matching output
  audio + subtitle basename for editing software.
- **Batch:** `[P1]`, `[P2]`, `[P3]`; output one audio per section or combined;
  upload TXT; download one or `.zip`. Keep sections small enough to recover
  without redoing everything.
- **History:** generated audio + subtitles + re-download + replay + reveal +
  delete + disk usage; nothing is deleted automatically. Clean it when large.

### Models + speed

| Model | When to use | Details |
|---|---|---|
| **VieNeu-TTS v3 Turbo INT8 (recommended default)** | Everyday CPU + Vietnamese + cloning + emotion | Bundled; ~312 MB; 48 kHz; fast CPU; `INSTALLER` version + extra FP32/GPU downloads as shown in app |
| **VieNeu-TTS v3 Turbo GPU NVIDIA** | Long work + supported NVIDIA + CUDA | Extra ~1.5 GB; `Cài hỗ trợ GPU`; driver; suitable CUDA; ~3.5 GB image for Docker; not macOS |
| **VieNeu-TTS v3 Turbo FP32** | Higher precision when needed | Extra ~453 MB; CPU; slower; not in base installer |
| **VieNeu-TTS v3 Nano** | Smaller + slower experiment | ~400 MB; 24 kHz; 11 voices; Vietnamese + cloning; weaker English + quality; not faster on verified test hardware |
| **Supertonic 3** | Non-Vietnamese + 31-language voices | Optional ~400 MB; 44.1 kHz; 10 shared F1–F5 + M1–M5; no cloning + no Vietnamese-quality claim; downloaded `LICENSE` + model card; OpenRAIL-M |
| **Kokoro-82M** | Native foreign-language voices | Optional ~350 MB + ~22 MB phonemizer; 24 kHz; **41 voices; 8 groups**; English US/UK, Spanish, French, Italian, Portuguese, Hindi + optional Japanese ~52 MB + Chinese ~25 MB; no Vietnamese; no cloning + emotion; optional NVIDIA GPU |
| **Kokoro-82M GPU NVIDIA** | Faster long Kokoro on supported NVIDIA | Original weights + phonemizer + GPU support; no cloning + emotion; check driver + CUDA; no Vietnamese |

**Supertonic 3 languages:** English, Vietnamese, Japanese, Korean, French,
German, Spanish, Portuguese, Italian, Russian, Indonesian, Hindi, Arabic,
Turkish, Dutch, Polish, Ukrainian, Swedish, Danish, Finnish, Greek, Czech,
Slovak, Hungarian, Romanian, Bulgarian, Croatian, Slovenian, Estonian, Latvian,
Lithuanian. **No Chinese.** Quality + speed vary; don’t choose Vietnamese with a
model that cannot read it. Hardware greyed out in app cannot run that model;
hover for reason.

**CPU speed reference (verified, not a promise for your machine):** VieNeu Turbo
INT8: minute of speech ~30 seconds on Intel Core i7-8650U; ~5 minutes for 10
minutes of audio on Intel Core i7 4-core; long tests show disk streaming +
memory use. Other machines + models differ. `Speed` adjusts output after speech
inference; it does not make inference itself proportionally faster.

---

## API for other apps

While open, **Hupesi TTS** serves `http://127.0.0.1:8001` (alias `localhost`).
No key + no content collection on the same machine. Only **same-machine** apps
need no key by default. Send correctly spelled `voice_id`, e.g. **Minh Đức**;
get exact current IDs from `GET /voices`, including saved cloned voices. Save
voice + rights confirmation in app first. No public clone-from-file API; Supertonic
+ Kokoro cloning is unsupported.

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/health` | status, model, CPU/GPU, sample rate, languages + capabilities |
| `GET` | `/voices` | built-in + saved voice IDs |
| `GET` / `POST` | `/stream` | real-time chunked WAV; `POST` JSON; optional `api_key` query for media |
| `POST` | `/api/tts/generate` | complete WAV/MP3; speed, pauses, emotion, model options, `language`, `voice_id` |
| `POST` | `/api/tts/generate-with-subtitles` | audio + `.srt`; sentence timing |
| `POST` | `/api/tts/conversation` | multi-speaker dialogue |
| `GET` | `/hupesi-tts.md` | generated agent-ready guide |
| `GET` | `/docs` | interactive Swagger |
| `GET` | `/openapi.json` | OpenAPI schema |

**Pronunciation + emotion + pause** work through relevant APIs. Check actual
schemas; don’t invent parameters. Input + output examples + schemas in
[docs/hupesi-tts.md](docs/hupesi-tts.md) and
[Postman collection](docs/postman/Hupesi-TTS.postman_collection.json); set
`baseUrl` + `apiKey`. **Do not hardcode sample rate;** read `/health` / WAV
header. `X-Sample-Rate` applies only where documented; subtitles return sample
rate in JSON when documented. `X-API-Key` **or** `Authorization: Bearer <key>`
for other machines; key query `&api_key=<key>` for `/stream`. Never put real
keys in Git + logs; examples use placeholders.

```python
import requests

r = requests.post(
    "http://127.0.0.1:8001/api/tts/generate",
    json={"text": "Xin chào từ phần mềm khác.", "voice_id": "Minh Đức"},
    timeout=300,
)
r.raise_for_status()
with open("speech.wav", "wb") as output:
    output.write(r.content)
```

### Other machines on your LAN

Off by default; otherwise only same-machine calls + no key. To allow local
network access:

1. **Settings → Allow other machines to access the API.**
2. **Restart now.** Windows firewall: **Allow → Private**. Linux firewall e.g.
   `sudo ufw allow 8001/tcp`; Windows firewall checks.
3. Copy `http://<server-ip>:8001` + API key from Settings.
4. Send `X-API-Key`. **New key** revokes old immediately. Other machines cannot
   view history + settings; restricted speech endpoints only.

Only trusted networks. Key + content travel **unencrypted HTTP**. Internet
exposure needs HTTPS tunnel + key, not router port forwarding. Port in use:
quit app, choose **Settings → Server port**, restart. `PORT=9000`, `PORT=...`
shell syntax for supported hosts.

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

First run downloads ~312 MB VieNeu model to `models/hf_cache`; GPU path ~1 GB.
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
- **Disclose AI:** generated speech must not pretend to be human; publicly
  released real-person imitation + generated voice must clearly say
  **This voice was generated by AI**. Keep metadata `AI-generated` label.
- **Model restrictions:** Supertonic 3 OpenRAIL-M; Kokoro Apache-2.0 + optional
  GPL phonemizer components; no impersonation without consent + no removing
  license requirements. Hupesi TTS app users + model providers each remain
  responsible. **No warranty**; Hupesi TTS + model authors aren’t liable where
  law permits. Hupesi TTS name + logo aren’t granted by Apache-2.0.
- Full terms: [DIEU-KHOAN.md](DIEU-KHOAN.md); voice-cloning proof may be
  required by terms + law; app itself doesn’t verify.

---

## Troubleshooting

| Problem | What to check |
|---|---|
| **No speech / connection error** | Backend `http://127.0.0.1:8001` + key + `GET /health`; read actual error; retry **Retry connection**; wait model; restart; correct `VITE_API_URL`; no port conflict |
| **Model not ready / greyed out / download failed** | disk + Internet + Hugging Face/PyPI blocks + antivirus + `LICENSE`; retry Download; partial files resume; don’t paste keys |
| **No internet** | bundled INT8 works offline after install; optional FP32 + models + updates + cloned-voice downloads don’t; Kokoro needs model + phonemizer |
| **No voice** | `GET /voices`; model ready; exact `voice_id`; Vietnamese-only vs Kokoro/Supertonic restrictions; reselect voice |
| **Unsupported language** | active model `languages` + supported list; choose VieNeu/Supertonic/Kokoro matching; language doesn’t translate; reject unsupported `language` / `voice_id` |
| **Emotion/pause wrong** | correct tag + model support; pause max `10s`; remove incompatible Kokoro emotion; stable output regeneration caveats |
| **Word pronunciation** | dictionary + correct reading + model/language support; Vietnamese dictionary doesn’t apply to Kokoro |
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

**Hupesi TTS** © **Festus Mutuku**, based on **VieNeu-TTS** © **Phạm Nguyễn
Ngọc Bảo**. **Apache License 2.0.** App + source remain independent; no
official product claim for VieNeu-TTS, Supertone, Kokoro, Supertonic, or other
authors. Full text [LICENSE](LICENSE), modifications + attribution [NOTICE],
third-party details [THIRD-PARTY-NOTICES.md], licenses downloaded with optional
models + packages.

- **VieNeu-TTS** — Phạm Nguyễn Ngọc Bảo; Apache-2.0; [source](https://github.com/pnnbao97/VieNeu-TTS); [Hugging Face](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo).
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
