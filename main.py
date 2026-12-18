import os
line = "Day three of my five-minute task: I've been 'almost done' so long the task now asks me for a bedtime story."
out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
