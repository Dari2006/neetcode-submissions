class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} # occurences of each value
        freq = [[] for i in range(len(nums) + 1)] # index is number of occurences,
                                                  # value is list of numbers

        for n in nums:
            count[n] = count.get(n, 0) + 1  # number : occurences

        for n, c in count.items(): # for each key : value pair
            freq[c].append(n) # append number n (number) at index c (occurences)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for val in freq[i]:
                res.append(val)
                if len(res) == k:
                    return res