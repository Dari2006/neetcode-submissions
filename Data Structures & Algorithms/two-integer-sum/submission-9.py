class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # val : index, map of seen elements
        res = [] * 2
        for i, n in enumerate(nums):
            
            
            difference = target - n
            if difference in seen:
                return [seen[difference], i]

            seen[n] = i