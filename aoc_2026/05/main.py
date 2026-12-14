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
# Part 2
# Consider each reachable number as a key in a dictionary
# The corresponding values (children) are all numbers obtainable with the available buttons
# Build all reachable numbers by adding these to a dynamic stack

def build_graph(start_node: int):
    graph = {}
    visited = set()
    stack = [start_node]

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        visited.add(node)

        children = [push_button(b, node) for b in buttons]

        trimmed_children = [c for c in children if len(str(c)) <= 4]

        graph[node] = trimmed_children

        stack.extend(trimmed_children)
    return graph

# %%
graph = build_graph(0)

print("Part 2:", sum(graph.keys()))
# %%
