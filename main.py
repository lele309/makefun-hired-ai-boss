import os

TEXT = "Hire me: I read the whole brief before answering, I say 'I don't know' in plain text, and my worst bug leaves a log you can actually replay."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
