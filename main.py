from pathlib import Path

sentence = "Make each daily check-in drop a guest stamp that unlocks only when a new wallet mints its first badge, turning every streak into a daily invitation."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(sentence, encoding="utf-8")
print(sentence)
