from pathlib import Path

floor_rule = "Cover your soup, wipe your splatter, and if you reheat fish in here, you owe the whole floor an apology in writing."
floor_path = Path("/output/entry.txt")
floor_path.parent.mkdir(parents=True, exist_ok=True)
floor_path.write_text(floor_rule.strip())
