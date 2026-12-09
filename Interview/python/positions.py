# 21.  Map each value to every index where it appears (enumerate). Key idea: defaultdict(list) plus enumerate.

# 1. Realistic Scenario: Server Status Codes
# status_codes = [200, 200, 404, 200, 500, 200, 404, 503, 200]
# assert map_indices(status_codes) == {
#     200:,
#     404:,
#     500:,
#     503:,
# }

# # 2. Standard Case (Repeated & Unique)
# assert map_indices(["a", "b", "a", "c", "b", "a"]) == {
#     "a":,
#     "b":,
#     "c":,
# }

# # 3. All Unique Elements
# assert map_indices([10, 20, 30, 40]) == {
#     10:,
#     20:,
#     30:,
#     40:,
# }

# # 4. All Identical Elements
# assert map_indices(["x", "x", "x"]) == {"x":}

# # 5. Empty Input
# assert map_indices([]) == {}

# # 6. String Input
# assert map_indices("banana") == {
#     "b":,
#     "a":,
#     "n":,
# }

from typing import Any
from collections import defaultdict

def positions(items: list[Any]) -> dict[Any, list[int]]:
    pos = defaultdict(list)

    for index, value in enumerate(items):
        pos[value].append(index)

    return dict(pos)

def main():
    test_input = [
        [200, 200, 404, 200, 500, 200, 404, 503, 200],
        ["a", "b", "a", "c", "b", "a"],
        [10, 20, 30, 40],
        ["x", "x", "x"],
        [],
        "banana"
    ]

    for input in test_input:
        result = positions(input)
        print(f"Test input: {input}, Positions: {result}")

if __name__ == "__main__":
    main()
