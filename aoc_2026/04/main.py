# %%
import sys
from itertools import permutations
root_path = "/home/onyxia/work/advent-of-code/aoc_2026"
sys.path.insert(0, root_path)

from aoc_local_tools import parse_data
# %%
data = parse_data(f"{root_path}/04/data/data1.txt")
# %%
def validate_pattern(pattern: str, barcode: str) -> bool:
    barcode_length = len(barcode)
    pattern_length = len(pattern)

    n = barcode_length // pattern_length
    r = barcode_length % pattern_length

    barcode_to_check = pattern*n + pattern[:r]

    return compare_barcodes(barcode, barcode_to_check)

def compare_barcodes(barcode: str, barcode_filled: str) -> bool:
    if len(barcode) != len(barcode_filled):
        return False
    
    for i in range(len(barcode)):
        if (barcode[i] != barcode_filled[i]) and (barcode[i] != "?"):
            return False
    return True

tests0 = {
    "rgbrgbrgbr": "rgb",
    "?rv": "vr",
    "o??v???y": "ovyvo",
    "??bg?v??": "bvbg",
    "??b?????": "b",
    "???": "r",
}

for barcode, pattern in tests0.items():
    assert validate_pattern(pattern, barcode), f"Barcode {pattern} failed {barcode} "
print("All tests ok")

def extract_colors(barcode: str) -> set:
    colors_present = set(barcode.replace("?", ""))
    return colors_present

def validate_all_permutations(pattern: str, barcode: str) -> str | None:
    ps = ["".join(p) for p in permutations(pattern)]
    
    for p in ps:
        if validate_pattern(pattern=p, barcode=barcode):
            return p
    return None


def build_pattern(current_pattern: str, allowed_depth: int, barcode: str, colors_present: set) -> str | None:

    if current_pattern == "":
        current_pattern = "".join(colors_present)

    candidate = validate_all_permutations(pattern=current_pattern, barcode=barcode)
    if candidate:
        return candidate

    if len(current_pattern) < allowed_depth:
        for color in colors_present:
            new_pattern = current_pattern + color
            working_pattern = build_pattern(
                current_pattern=new_pattern,
                allowed_depth=allowed_depth,
                barcode=barcode,
                colors_present=colors_present
            )
            if working_pattern:
                return working_pattern

    return None

def find_optimal_pattern(barcode: str, verbose=False) -> str | None:
    colors_present = extract_colors(barcode=barcode)
    if not colors_present:
        colors_present = {"r"}

    for i in range(len(colors_present), len(barcode)+1):
        if verbose:
            print(i)
        res = build_pattern(current_pattern="", allowed_depth=i, barcode=barcode, colors_present=colors_present)
        if res:
            return res
    return None

# %%
# Part1
ans = 0
for barcode in data:
    pattern = find_optimal_pattern(barcode)
    if not pattern:
        raise ValueError("No pattern")
    else:
        ans += len(pattern)

# %%
# Part2
the_barcode = "".join(data)
find_optimal_pattern(the_barcode, verbose=True)
# %%
