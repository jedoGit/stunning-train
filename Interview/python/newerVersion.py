# 37.  Which version is newer: "1.10.0" or "1.9.3"? (tuples). Key idea: compare tuples of ints, not strings.

def newer_version(a: str, b: str) -> str:
    def parse(v: str) -> tuple[int]:
        # create a tuple of the version numbers: "1.9.3" -> (1, 9, 3)
        res = tuple(int(c) for c in v.split("."))
        return res
    # tuple comparison compares element by element
    return a if parse(a) > parse(b) else b


def main():
    ver_a = "1.10.0"
    ver_b = "1.8.5"

    res = newer_version(ver_a, ver_b)
    print(f"Newer Version: {res}")

if __name__ == "__main__":
    main()