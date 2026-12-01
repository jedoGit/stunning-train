# 10.  Return the first repeated ticket ID, or None (set). Key idea: check before you add.

# sample input:
# ids = [
#     "f47ac10b-58cc-4372-a567-0e02b2c3d479",
#     "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
#     "1b9d6bcd-bbfd-4b2d-9b5d-ab8dfbbd4bed",
#     "6ec0bd7f-11c0-43da-975e-2a8ad9ebae0b",
#     "2c5ea4c0-4067-11e9-8bad-9b1deb4d3b7d"
#     "f47ac10b-58cc-4372-a567-0e02b2c3d479",
# ]


def first_repeat(ids: list[str]) -> None | str:
    seen = set()
    for id in ids:
        if id in seen:
            return id
        seen.add(id)
    return None

def main():

    ids1 = [
        "f47ac10b-58cc-4372-a567-0e02b2c3d479",
        "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
        "1b9d6bcd-bbfd-4b2d-9b5d-ab8dfbbd4bed",
        "6ec0bd7f-11c0-43da-975e-2a8ad9ebae0b",
        "2c5ea4c0-4067-11e9-8bad-9b1deb4d3b7d",
        "f47ac10b-58cc-4372-a567-0e02b2c3d479",
    ]

    ids2 = [
        "f47ac10b-58cc-4372-a567-0e02b2c3d479",
        "9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d",
        "1b9d6bcd-bbfd-4b2d-9b5d-ab8dfbbd4bed",
        "6ec0bd7f-11c0-43da-975e-2a8ad9ebae0b",
        "2c5ea4c0-4067-11e9-8bad-9b1deb4d3b7d",
        "f47ac10b-58cc-4372-a567-0e02b2c3d473",
    ]

    print(f"First Repeat ID: {first_repeat(ids1)}", end="\n")
    print(f"First Repeat ID: {first_repeat(ids2)}")

if __name__ == "__main__":
    main()