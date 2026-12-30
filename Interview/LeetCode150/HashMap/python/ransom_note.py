from typing import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # we'll use Counter() to give us the count of each characters in the two input string
        rn_count = Counter(ransomNote)
        m_count = Counter(magazine)

        # Let's perform subtraction of the values in the Counter. This will mutate m_count
        m_count.subtract(rn_count)

        #  if using m_count.subtract(rn_count), this is not multiset operation.
        # {a: 1, b: 1} - {a: 2} = {a: -1, b: 1}
        # {b: 1} - {a: 1} = {a: -1, b: 1}
        # {a: 2, b: 1} - {a: 2} -  = {a: 0, b: 1}
        # print(f"{dict(m_count)}")
        result = any(val < 0 for val in m_count.values())
        # print(f"{result}")

        return not result

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # we'll use Counter() to give us the count of each characters in the two input string
        rn_count = Counter(ransomNote)
        m_count = Counter(magazine)

        # We just need to make sure that each chars in the Ransome note exists in the magazine and the 
        # magazine should have at least that number of characters or more.
        res = rn_count - m_count

        # {a: 2} - {a: 1, b: 1} = {a: 1}
        # {a: 1} - {b: 1} = {a: 1}
        # {a: 2} - {a: 2, b: 1} = {}
        # we have to return a boolean so we use not.
        # not {a: 1} returns false because evaluating a non empty Counter returns true
        # not {} returns true because evaluating an empty Counter returns false
        return True if res == {} else False