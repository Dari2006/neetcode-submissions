class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = [0] * len(height)
        sufix = [0] * len(height)

        currMax = height[0]
       
        for i in range (1, len(height)):
            prefix[i] = currMax
            if height[i] > currMax:
                currMax = height[i]

        currMax = height[len(height) - 1]
        for i in range(len(height) - 2, -1, -1):
            sufix[i] = currMax
            if height[i] > currMax:
                currMax = height[i]

        l = 0
        r = len(height) - 1
        total = 0
        for i in range(len(height)):
            sum = min(prefix[i], sufix[i]) - height[i]
            if sum > 0:
                total += sum

        return total