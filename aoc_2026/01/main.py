# %%
import sys
import pandas as pd
root_path = "/home/onyxia/work/advent-of-code/aoc_2026"
sys.path.insert(0, root_path)

from aoc_local_tools import parse_data

# %%
## Kladd

data = parse_data(f"{root_path}/01/data/data1.txt")
ans1 = (
    pd.DataFrame(data, columns=["cga"])
        .value_counts()
        .head(3)
        .reset_index()
        .cga
        .astype(int)
        .product()
)

print(ans1)
# %%
data = parse_data(f"{root_path}/01/data/data1.txt")
ans2 = (
    pd.DataFrame(data, columns=["cga"])
        .value_counts()
        .tail(3)
        .reset_index()
        .cga
        .astype(int)
        .product()
)
print(ans2)
# %%
# Felles funksjon

def calculate_product(
    data: list,
    n: int,
    most_common: bool
) -> int:
    
    counts = pd.Series(data).value_counts()
    selected = counts.head(n) if most_common else counts.tail(n)
    return int(selected.index.astype(int).to_numpy().prod())
# %%
ans1 = calculate_product(data, n=3, most_common=True)
ans2 = calculate_product(data, n=3, most_common=False)

print(ans1)
print(ans2)
# %%
