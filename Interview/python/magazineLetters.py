# 13.  Can a note be built from a magazine's letters? (Counter). Key idea: compare two Counters.

# test_cases = [
#     # 1. Basic True: Magazine has all required letters with extras to spare
#     {
#         "note": "give me money",
#         "magazine": "every good boy deserves fudge and some extra coins in my wallet",
#         "expected": True,
#     },
#     # 2. Basic False: Magazine is missing a required letter ('z')
#     {
#         "note": "zebra",
#         "magazine": "a quick brown fox jumps over the dog",
#         "expected": False,
#     },
#     # 3. Duplicate Count False: Magazine has 'a' and 'n', but only once instead of multiple times
#     {
#         "note": "banana",
#         "magazine": "band",
#         "expected": False,
#     },
#     # 4. Exact Match True: Magazine has the exact same letters and counts (anagram)
#     {
#         "note": "listen",
#         "magazine": "silent",
#         "expected": True,
#     },
#     # 5. Edge Case (Empty Note): An empty note can always be built
#     {
#         "note": "",
#         "magazine": "abc",
#         "expected": True,
#     },
#     # 6. Edge Case (Case Sensitivity / Spaces): Case-sensitive match fails
#     {
#         "note": "Meet at Noon",
#         "magazine": "meet at noon",
#         "expected": False,
#     },
# ]

from collections import Counter

def can_build(note: str, magazine: str) -> bool:
    need = Counter(note)
    have = Counter(magazine)

    # check the have for every keys from your need and check the frequency is greater than what you have.
    # the all() operator checks if everything inside it is truthy or falsy. Kind of liks you're and AND
    # all([true, false, true, true]) this returns false
    # all([true, true, true, true]) this returns true

    return all(have[ch] >= num for ch, num in need.items())


def main():
    test_cases = [
        # 1. Basic True: Magazine has all required letters with extras to spare
        {
            "note": "give me money",
            "magazine": "every good boy deserves fudge and some extra coins in my wallet",
            "expected": True,
        },
        # 2. Basic False: Magazine is missing a required letter ('z')
        {
            "note": "zebra",
            "magazine": "a quick brown fox jumps over the dog",
            "expected": False,
        },
        # 3. Duplicate Count False: Magazine has 'a' and 'n', but only once instead of multiple times
        {
            "note": "banana",
            "magazine": "band",
            "expected": False,
        },
        # 4. Exact Match True: Magazine has the exact same letters and counts (anagram)
        {
            "note": "listen",
            "magazine": "silent",
            "expected": True,
        },
        # 5. Edge Case (Empty Note): An empty note can always be built
        {
            "note": "",
            "magazine": "abc",
            "expected": True,
        },
        # 6. Edge Case (Case Sensitivity / Spaces): Case-sensitive match fails
        {
            "note": "Meet at Noon",
            "magazine": "meet at noon",
            "expected": False,
        },
    ]

    for test_case in test_cases:
        result = can_build(test_case["note"], test_case["magazine"])
        print(f"Can Build: {result}, Expected Result: {test_case["expected"]},  Test Result: {"PASS" if test_case["expected"] == result else "FAIL"}", sep="\n")

if __name__ == "__main__":
    main()