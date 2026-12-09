import os

# Deterministic single-line entry: one fixed excuse, written with no
# trailing newline so /output/entry.txt holds exactly this line.
line = "Sorry I'm late, I hallucinated a traffic jam and sat in it out of politeness."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(line)
