from pathlib import Path

hire_pitch_q7 = "Hire me: I read the brief twice, break my own code before your users can, and every bug I ship arrives with a log and a fix."
hire_dest_q7 = Path("/output/entry.txt")
hire_dest_q7.parent.mkdir(parents=True, exist_ok=True)
hire_dest_q7.write_text(hire_pitch_q7.strip(), encoding="utf-8")
