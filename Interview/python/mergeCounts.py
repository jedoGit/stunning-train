# 38.  Merge severity counts from two scans (Counter). Key idea: Counter(a) + Counter(b).

    # scan_1 = {"CRITICAL": 2, "HIGH": 5, "LOW": 10}
    # scan_2 = {"CRITICAL": 1, "MEDIUM": 4, "LOW": 3}

from collections import Counter

def merge_counts(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    # counter treats the value of the dict as the count for that key.
    return dict(Counter(a) + Counter(b))


def main():

    scan_1 = {"CRITICAL": 2, "HIGH": 5, "LOW": 10}
    scan_2 = {"CRITICAL": 1, "MEDIUM": 4, "LOW": 3}

    res = merge_counts(scan_1, scan_2)

    print(f"Merged Counts: {res}")

if __name__ == "__main__":
    main()