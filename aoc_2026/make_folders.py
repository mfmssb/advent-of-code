# %%
from pathlib import Path

# %%
root_dir = Path("/home/onyxia/work/advent-of-code/aoc_2026")

for d in range(1, 13):
    day_dir = root_dir / f"{d:02d}"
    data_dir = day_dir / "data"

    data_dir.mkdir(parents=True, exist_ok=True)

    (day_dir / "main.py").touch(exist_ok=True)

    for i in range(3):
        (data_dir / f"data{i}.txt").touch(exist_ok=True)
# %%
