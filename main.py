import os

LINE = "Please don't blame me; the snacks unionized at midnight and walked out, still chilled."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
