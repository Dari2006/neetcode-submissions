class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1  # use 2 pointer tehnique
        maxVal = -1
        while l < r:
            currArea = min(heights[l], heights[r]) * (r -l)
            if currArea > maxVal:
                maxVal = currArea

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxVal