class Solution:
    def isHappy(self, n: int) -> bool:
        # Idea is we use algo to compute n, at some point n will be equal to 1. If so, return True.
        # If n repeats to a number we've seen in the past, then at that point, it just loops and we want to return False.

        seen = set()

        # loop detector, if it shows up in seen, then while loop exits and we return False
        while n not in seen:
            seen.add(n)

            # compute N
            n = self.computeN(n)

            if n == 1:
                return True

        return False

    def computeN(self, n: int) -> int:
        res = 0

        while n > 0:
            digit = n % 10
            res += (digit**2)
            n = (n // 10)

        return res