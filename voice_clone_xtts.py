"""
XTTS-v2 Voice Cloning Prototype
Record a short voice sample → type any text → hear it in your voice.
Model: coqui/XTTS-v2  (downloads ~2 GB on first run)
"""

import os
import tempfile
import gradio as gr
import torch

# ── bundled ffmpeg (no system install required) ────────────────────────────────
import imageio_ffmpeg
_ffmpeg_dir = os.path.dirname(imageio_ffmpeg.get_ffmpeg_exe())
os.environ["PATH"] = _ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")

# ── model ──────────────────────────────────────────────────────────────────────
os.environ["COQUI_TOS_AGREED"] = "1"

from TTS.api import TTS

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[XTTS] Using device: {DEVICE}")

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(DEVICE)
print("[XTTS] Model loaded.")

# ── synthesis ──────────────────────────────────────────────────────────────────

def synthesise(ref_path: str, text: str, language: str):
    """
    ref_path : file path from Gradio mic recording or upload (wav/m4a/mp3/…)
    text     : target text to speak
    language : BCP-47 language code
    """
    if ref_path is None:
        return None, "Record or upload a voice sample first."
    if not text.strip():
        return None, "Enter the text you want to synthesise."

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as out_f:
        out_path = out_f.name

    try:
        tts.tts_to_file(
            text=text,
            speaker_wav=ref_path,
            language=language,
            file_path=out_path,
        )
        return out_path, "Done!"
    except Exception as e:
        return None, f"Error: {e}"

# ── UI ─────────────────────────────────────────────────────────────────────────

LANGUAGES = [
    ("English",    "en"),
    ("Hindi",      "hi"),
    ("French",     "fr"),
    ("Spanish",    "es"),
    ("German",     "de"),
    ("Italian",    "it"),
    ("Portuguese", "pt"),
    ("Polish",     "pl"),
    ("Turkish",    "tr"),
    ("Russian",    "ru"),
    ("Dutch",      "nl"),
    ("Czech",      "cs"),
    ("Arabic",     "ar"),
    ("Chinese",    "zh-cn"),
    ("Japanese",   "ja"),
    ("Korean",     "ko"),
    ("Hungarian",  "hu"),
]

with gr.Blocks(title="XTTS-v2 Voice Cloning") as demo:
    gr.Markdown("# XTTS-v2 Voice Cloning\nRecord **5–10 s** of your voice, type text, click Generate.")

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### Step 1 — Capture your voice")
            mic_input = gr.Audio(
                sources=["microphone", "upload"],
                type="filepath",
                label="Voice sample (mic or upload WAV / MP3 / M4A)",
            )
            gr.Markdown("_Tip: speak clearly for 5–10 s. Background noise degrades quality._")

        with gr.Column(scale=1):
            gr.Markdown("### Step 2 — Enter text")
            text_input = gr.Textbox(
                label="Text to synthesise",
                placeholder="Type anything here …",
                lines=4,
            )
            lang_dropdown = gr.Dropdown(
                choices=[(name, code) for name, code in LANGUAGES],
                value="en",
                label="Language",
            )
            generate_btn = gr.Button("Generate", variant="primary")

    gr.Markdown("### Output")
    audio_out = gr.Audio(label="Cloned speech", type="filepath", autoplay=True)
    status_out = gr.Textbox(label="Status", interactive=False)

    generate_btn.click(
        fn=synthesise,
        inputs=[mic_input, text_input, lang_dropdown],
        outputs=[audio_out, status_out],
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, inbrowser=True)
