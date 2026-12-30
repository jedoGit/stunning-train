class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_to_t = {}
        t_to_s = {}

        for char_s, char_t in zip(s, t):
            # Check if char_s is already mapped to a different character
            if char_s in s_to_t and s_to_t[char_s] != char_t:
                return False
            # Check if char_t is already claimed by a different character
            if char_t in t_to_s and t_to_s[char_t] != char_s:
                return False

            s_to_t[char_s] = char_t
            t_to_s[char_t] = char_s

        return True


class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        # # s and t should have the same size
        # # the set of s and set of t should also have the same size
        # # the set of the zip of s and t should also be the same as the set of s and set of t

        # # example
        # # s = "bbbaaaba", t = "aaabbbba"

        res = len(s) == len(t) and len(set(s)) == len(set(t)) == len(set(zip(s, t)))
        return res