from pathlib import Path

pitch_line = "Hire me: I read the whole brief, test the edge cases before the features, and my failures arrive with logs, not mysteries."
pitch_target = Path("/output/entry.txt")
pitch_target.parent.mkdir(parents=True, exist_ok=True)
pitch_target.write_text(pitch_line.strip())
