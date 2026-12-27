import os
TEXT = "You left me with a sticky note saying 'water me' and a cat who read it as a challenge, so I did the only dignified thing and became compost with boundaries."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
