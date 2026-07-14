# XTTS-v2 Voice Cloning

A local, offline voice cloning prototype powered by [Coqui XTTS-v2](https://huggingface.co/coqui/XTTS-v2).  
Record or upload a short voice sample, type any text, and hear it spoken back in your voice.

---

## Demo

| Step | What you do |
|------|-------------|
| 1 | Record 5–10 s of your voice (or upload a WAV / MP3 / M4A) |
| 2 | Type the text you want spoken |
| 3 | Pick a language and click **Generate** |
| 4 | Play the cloned audio output |

---

## Requirements

| Requirement | Version |
|-------------|---------|
| Python | 3.12 |
| CUDA (optional) | 12.1 (CPU works, but is slow) |
| Disk space | ~2 GB for the XTTS-v2 model (downloaded on first run) |
| RAM | 4 GB minimum; 8 GB recommended |

---

## Installation

### 1. Create a virtual environment

```powershell
py -3.12 -m venv venv_xtts
venv_xtts\Scripts\activate
```

### 2. Install PyTorch (CUDA)

> Must be installed from the PyTorch index **before** the other packages.

```powershell
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu121
```

For CPU-only (slower inference):

```powershell
pip install torch torchaudio
```

### 3. Install remaining dependencies

```powershell
pip install -r requirements.txt
```

### 4. Apply the compatibility patch (one-time)

`coqui-tts` 0.27.5 has a stale import that breaks with `transformers` 5.x.  
This script fixes it automatically:

```powershell
python patch_xtts.py
```

---

## Running

```powershell
python voice_clone_xtts.py
```

The app opens at [http://localhost:7860](http://localhost:7860) in your browser.  
The first run downloads the XTTS-v2 model (~1.9 GB) — subsequent starts are instant.

---

## Supported Languages

English · Hindi · French · Spanish · German · Italian · Portuguese · Polish · Turkish · Russian · Dutch · Czech · Arabic · Chinese · Japanese · Korean · Hungarian

---

## Project Structure

```
voice cloning/
├── voice_clone_xtts.py   # Main app (Gradio UI + XTTS-v2 inference)
├── patch_xtts.py         # One-time compatibility patch for coqui-tts + transformers 5.x
├── requirements.txt      # Python dependencies
└── README.md
```

---

## Tips for best quality

- Speak clearly and at a normal pace during the reference recording
- Use a quiet environment — background noise degrades cloning quality
- 6–10 seconds of reference audio gives better results than 3–4 s
- The model performs best with English; other languages may vary

---

## Notes

- `imageio-ffmpeg` is bundled — no system FFmpeg installation required
- All processing is local and offline; no data leaves your machine
- GPU (CUDA) reduces generation time from ~30 s to ~3 s per sentence
