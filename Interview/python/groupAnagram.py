# 14.  Group words that are anagrams of each other (defaultdict). Key idea: the sorted letters are the key.

# Sample input:
# words = ["eat", "tea", "tan", "ate", "nat", "bat"]

# The idea is to sort each word and use this word as the key to a default dictionary. Add this word to the key if it exists and if not, create a new key with 
# an empty list.

from collections import defaultdict

def group_anagrams(words: list[str]) -> list[list[str]]:
    group = defaultdict(list)

    for word in words:
        key = "".join(sorted(word))
        group[key].append(word)

    return list(group.values())

def main():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(f"Input: {words}")
    print(f"Group Anagrams: {group_anagrams(words)}")


if __name__ == "__main__":
    main()