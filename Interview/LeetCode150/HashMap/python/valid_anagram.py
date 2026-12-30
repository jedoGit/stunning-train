from typing import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        s_cnt = {}
        t_cnt = {}

        # Build our char freq map
        for i in range(len(s)):
            s_cnt[s[i]] = s_cnt.get(s[i], 0) + 1
            t_cnt[t[i]] = t_cnt.get(t[i], 0) + 1

        # We'll check that each key and val are equal
        for k in s_cnt:
            if s_cnt.get(k) != t_cnt.get(k):
                return False
           
        return True

        
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_ctr = Counter(s)
        t_ctr = Counter(t)

        return s_ctr == t_ctr