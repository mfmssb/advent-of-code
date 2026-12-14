# %%
from typing import Any


import sys

root_path = "/home/onyxia/work/advent-of-code/aoc_2026"
sys.path.insert(0, root_path)
from aoc_local_tools import parse_data

# %%
data = parse_data(f"{root_path}/06/data/data1.txt")
# %%
untangled: dict[str, set] = {}
for instruction in data:
    main_light, _, rest = instruction.partition("-")
    
    if _ != "-":
        raise ValueError()

    connected_lights = set(rest.split(","))

    if untangled.get(main_light):
        untangled[main_light].update(connected_lights)
    else:
        untangled[main_light] = connected_lights

    for c in connected_lights:
        if untangled.get(c):
            untangled[c].update({main_light})
        else:
            untangled[c] = {main_light}
untangled
# %%
counts = {
    0: 0,
    1: 0,
    2: 0,
    3: 0,
    4: 0,
}
for k, v in untangled.items():
    counts[len(v)] += 1
counts
# %%

# %%
