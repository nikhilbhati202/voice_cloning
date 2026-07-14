"""
One-time patch for coqui-tts 0.27.5 + transformers 5.x compatibility.
Run once after installing requirements:  python patch_xtts.py
"""
import sys
import site
from pathlib import Path

target = (
    Path(site.getsitepackages()[0])
    / "TTS" / "tts" / "layers" / "tortoise" / "autoregressive.py"
)

OLD = "from transformers.pytorch_utils import isin_mps_friendly as isin"
NEW = "from torch import isin"

if not target.exists():
    print(f"[patch] File not found: {target}")
    sys.exit(1)

text = target.read_text(encoding="utf-8")

if NEW in text:
    print("[patch] Already patched — nothing to do.")
    sys.exit(0)

if OLD not in text:
    print(f"[patch] Expected line not found in {target}")
    print("        The package version may have changed; check manually.")
    sys.exit(1)

# remove the TODO comment line too if present
text = text.replace("# TODO: use torch.isin from Pytorch 2.4\n", "")
text = text.replace(OLD, NEW)
target.write_text(text, encoding="utf-8")
print(f"[patch] Patched successfully: {target}")
