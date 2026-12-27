from pathlib import Path

lid_rule = "If your lunch needs a lid, a wipe, and a warning label, it also needs a meeting room far from my desk."
lid_path = Path("/output/entry.txt")
lid_path.parent.mkdir(parents=True, exist_ok=True)
lid_path.write_text(lid_rule.strip())
