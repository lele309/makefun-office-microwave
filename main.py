from pathlib import Path

microwave_rule = "Kindly cover your soup, wipe your splatters, and never reheat fish unless you plan to apologize to the whole floor."
rule_path = Path("/output/entry.txt")
rule_path.parent.mkdir(parents=True, exist_ok=True)
rule_path.write_text(microwave_rule.strip())
