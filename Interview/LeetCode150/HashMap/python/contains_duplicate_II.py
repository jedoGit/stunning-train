class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {}

        for i, num in enumerate(nums):
            # check if theres a duplicate
            if num in seen:
                # there's a duplicate and let's check the indices
                if abs (i - seen.get(num)) <= k:
                    return True

            # we update the duplicate value with the new index or add what we've just seen to the seen map
            seen[num] = i

        return False