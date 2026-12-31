class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {} # k = element , v = index of element

        # loop through nums
        for i, n in enumerate(nums):
            # target = what we want to check from our map (tmp) + current element in nums (nums[i])
            tmp = target - nums[i]

            # check if tmp is in our map, if it is, that means we have a pair of numbers what equals the target
            if tmp in seen:
                return [i, seen.get(tmp)]
                
            seen[nums[i]] = i

        return []
            