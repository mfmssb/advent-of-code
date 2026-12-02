# %%
import sys

root_path = "/home/onyxia/work/advent-of-code/aoc_2026"
sys.path.insert(0, root_path)

from aoc_local_tools import parse_data
# %%

data = parse_data(f"{root_path}/02/data/data1.txt")
program = data[0]

PATTERN = "roygbv"

# %%
# Part 1

def run_program(
    program: str,
    verbose: bool=False
):
    current_waypoints = PATTERN
    distance = 0
    pattern_length = len(PATTERN)

    for current_color in program:
        current_color_index = current_waypoints.find(current_color)
        
        if current_color_index == 0:
            current_color_index += pattern_length
        
        if current_color_index == -1:
            current_waypoints = current_waypoints + PATTERN
            current_color_index = current_waypoints.find(current_color)

        distance += current_color_index
        
        if current_color_index == len(current_waypoints) - 1:
            current_waypoints = current_waypoints + PATTERN
        
        current_waypoints = current_waypoints[current_color_index:]

        if len(current_waypoints) < 2 * pattern_length:
            current_waypoints += PATTERN
        
        if verbose:
            print(f"Distance: {distance}, Current color = {current_color} (i={current_color_index}), Current waypoints = {current_waypoints}")
    
    return distance

# %%
tests1 = {
    "roygbv": 11,
    "vbgyor": 30,
    "vvvvvv": 35
}

for p, v in tests1.items():
    d = run_program(p)
    assert  d == v, f"Program '{p}' yields {d}. Expected {v}"
    print(p, "Passed test")
# %%

ans1 = run_program(program, verbose=False)
print("Part1:", ans1)
# %%
# Part 2
def sort_program(program: str) -> str:
    """ Build new string based on color counts """
    pattern = PATTERN[1:] + PATTERN[0]
    sorted_pattern = pattern[::-1]

    color_counts = {color: program.count(color) for color in sorted_pattern}
    
    new_prog = ""
    for color, color_count in color_counts.items():
        new_prog += color * color_count
    
    return new_prog

tests2 = {
    "vrvbvg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103
}

for p, v in tests2.items():
    sorted_p = sort_program(p)
    d = run_program(sorted_p)
    assert  d == v, f"Program '{p}' yields {d}. Expected {v}"
    print(p, "Passed test")

# %%
sorted_program = sort_program(program)
ans2 = run_program(sorted_program)
print(ans2)
# %%
