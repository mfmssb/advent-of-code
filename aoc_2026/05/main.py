# %%
import sys
import itertools

root_path = "/home/onyxia/work/advent-of-code/aoc_2026"
sys.path.insert(0, root_path)
from aoc_local_tools import parse_data

# %%
data = parse_data(f"{root_path}/05/data/data1.txt")

# %%
buttons = data[0].split(" ")

def button_right_concat_digit(num: int, to_add: int) -> int:
    if num == 0:
        return to_add
    return int(str(num) + str(to_add))

def button_times(num: int, to_mult: int) -> int:
    return num*to_mult

def button_divide(num: int, to_div: int) -> int:
    return num // to_div

def button_replace(num: int, a: int, b: int) -> int:
    res = str(num).replace(str(a), str(b))
    return int(res)

def button_oct(num: int) -> int:
    return int(format(num, 'o'))

def button_backspace(num: int) -> int:
    num_s = str(num)
    
    if len(num_s) == 1:
        return 0
    return int(num_s[:-1])

def push_button(button: str, num: int) -> int:
    button_stripped = button.replace("[", "").replace("]", "")
    if "*" in button_stripped:
        to_mult = int(button_stripped.replace("*", ""))
        return button_times(num, to_mult)
    
    if "/" in button_stripped:
        to_div = int(button_stripped.replace("/", ""))
        return button_divide(num, to_div)
    
    if "->" in button_stripped:
        a, _, b = button_stripped.partition("->")
        return button_replace(num, int(a), int(b))

    if button_stripped == "oct":
        return button_oct(num)
    
    if button_stripped == "bksp":
        return button_backspace(num)
    
    # case [A]
    return button_right_concat_digit(num, int(button_stripped))

def push_buttons(button_order: tuple, start_num: int) -> int:
    current_num = start_num
    for b in button_order:
        current_num = push_button(b, current_num)
    return current_num

# %%
all_permutations = []
atmost_button_presses = 3
for i in range(1, atmost_button_presses + 1):
    all_permutations.extend(list(itertools.product(buttons, repeat=i)))

# %%
# Part 1
all_nums = set()
for button_order in all_permutations:
    start_num = 0

    all_nums.add(push_buttons(button_order, start_num))

print("Part 1:", sum(all_nums))


# %%
tests = {
    1: "[9] [oct] [bksp]",
    2: "[9] [/2] [/2]",
    4: "[9] [/2]",
    5: "[9] [oct] [/2]",
    8: "[9] [*9] [bksp]",
    9: "[9]",
    11: "[9] [oct]",
    13: "[9] [oct] [oct]",
    36: "[9] [/2] [*9]",
    40: "[9] [*9] [/2]",
    49: "[9] [9] [/2]",
    81: "[9] [*9]",
    89: "[9] [*9] [1->9]",
    99: "[9] [9]",
    119: "[9] [oct] [9]",
    121: "[9] [*9] [oct]",
    143: "[9] [9] [oct]",
    729: "[9] [*9] [*9]",
    819: "[9] [*9] [9]",
    891: "[9] [9] [*9]",
    999: "[9] [9] [9]"
}

for ans, bs in tests.items():
    bs_list = bs.split(" ")
    start_num = 0
    current_num = start_num
    for b in bs_list:
        current_num = push_button(b, current_num)
    assert current_num == ans
    print(f"{bs:20}{ans:4}  OK!")
