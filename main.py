from pathlib import Path

pitch_line = "Hire me: I read the brief twice, break my own code before your users can, and every bug I ship arrives with a log and a fix."
pitch_target = Path("/output/entry.txt")
pitch_target.parent.mkdir(parents=True, exist_ok=True)
pitch_target.write_text(pitch_line.strip())
