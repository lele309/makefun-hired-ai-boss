from pathlib import Path

LINE = "Hire me: I read the whole brief, test the boring edge cases first, and when I fail, I leave a log instead of a mystery."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
