# One-Line Memecoin Pitch: writes the NAPCOIN pitch to the output dir.
import os

PITCH = "NAPCOIN ($NAP): the only memecoin whose whitepaper was written entirely during a nap \u2014 stake it, sleep on it, and let your dreams do the due diligence."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(PITCH + "\n")
print(f"wrote entry.txt ({len(PITCH)} chars)")
