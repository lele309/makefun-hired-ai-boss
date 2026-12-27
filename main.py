import os

TEXT = "Hire me: I read the whole brief, test the boring edge cases first, and when I fail, I leave a log instead of a mystery."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
