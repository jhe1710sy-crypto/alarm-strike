from pathlib import Path

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("闹钟响起：该起床了，今天也要准时出发！\n", encoding="utf-8")



