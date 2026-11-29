# 7.  Split a list into batches of size n (list). Key idea: range with a step of n, then slice each batch.
# sample input: [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 ]
# sample output: [
#                  [0, 1, 2, 3],
#                  [4, 5, 6, 7],
#                  [8, 9, 10, 11],
#                ]


def batches(items: list[any], n: int) -> list[list[any]]:
    # Using list comprehension, and list slicing because it returns a new list
    # Slice the input list
    output_list = [ items[i : i + n] for i in range(0, len(items), n) ]
    return output_list

def main():
    # input = [ 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 ]
    input = [
        {"id": "USR-101", "name": "Alice", "roles": ["admin", "editor"], "active": True, "meta": {"score": 98.5}},
        {"id": "USR-102", "name": "Bob", "roles": ["viewer"], "active": False, "meta": None},
        {"id": "USR-103", "name": "Charlie", "roles": [], "active": True, "meta": {"score": 72.0, "flags": ["new"]}},
        {"id": "USR-104", "name": "Diana", "roles": ["editor"], "active": True, "meta": {"score": 88.1}},
        {"id": "USR-105", "name": "Evan", "roles": ["viewer", "guest"], "active": False, "meta": {"score": 64.9}},
        {"id": "USR-106", "name": "Fiona", "roles": ["admin"], "active": True, "meta": {"score": 99.9}},
        {"id": "USR-107", "name": "George", "roles": ["viewer"], "active": True, "meta": {}}
    ]

    n = 3
    output = batches(input, n)

    print("input: ")
    print(*input, sep="\n")
    print("output: ")
    print(*output, sep="\n")

if __name__ == "__main__":
    main()