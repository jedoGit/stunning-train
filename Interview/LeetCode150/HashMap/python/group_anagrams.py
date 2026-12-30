from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # We'll build a dictionary where the key is the word and the value is a list of anagrams of that word
        word_anagram_map = {}

        for word in strs:
            # For each words, let's sort the letters. this sorted letter will be the key to the word anagram map
            key = "".join(sorted(word))
            
            if key not in word_anagram_map:
                word_anagram_map[key] = [word]
            else:
                # the key exist in the map, so let's get the value on that list
                # the value is a list of anagram words
                tmp_list = word_anagram_map.get(key)
                # let's append this new anagram word to the list
                tmp_list.append(word)
                # let's save the list back and map it to the key
                word_anagram_map[key] = tmp_list

        return list(word_anagram_map.values())


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # We'll build a dictionary where the key is the word and the value is a list of anagrams of that word
        word_anagram_map = {}

        for word in strs:
            # For each words, let's sort the letters. this sorted letter will be the key to the word anagram map
            key = "".join(sorted(word))
            
            # get the key/value pair from the map. return an empty list if the key does not exist
            value = word_anagram_map.get(key, [])
            # append the word to the value
            value.append(word)
            # save it back to the key
            word_anagram_map[key] = value

        return list(word_anagram_map.values())

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # We'll build a dictionary where the key is the word and the value is a list of anagrams of that word
        word_anagram_map = defaultdict(list)

        for word in strs:
            # For each words, let's sort the letters. this sorted letter will be the key to the word anagram map
            key = "".join(sorted(word))
            
            # get the value pointed by the key. 
            # since this is a default dictionary initialized with list, it will return an empty list if the key does not exist,
            # let's append the word to the list
            # let's save it back the updated tmp list map to the key
            word_anagram_map[key].append(word)

        return list(word_anagram_map.values())

        