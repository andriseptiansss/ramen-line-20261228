from pathlib import Path

line = (
    "Simmer 1L water, 2 stock cubes, ginger and garlic 10 min, take it off "
    "the heat and whisk in 2 tbsp miso, cook fresh noodles 2 min in it, top "
    "with a 6-min egg, spring onion, chilli oil and lime."
)

out = Path("/output/entry.txt")
if not out.parent.exists():
    out = Path(__file__).with_name("output") / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
print(len(line), line)
