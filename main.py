import os

ENTRY = "I kept telling myself I'd start after lunch. I've now had four lunches and still haven't started it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)
