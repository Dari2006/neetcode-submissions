class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s2) < len(s1):
            return False

        freqS1 = Counter(s1)
        freqS2 = {}
        l = 0
        r = len(s1) - 1
        for i in range (r + 1):
            freqS2[s2[i]] = freqS2.get(s2[i], 0) + 1

        while r < len(s2):
            print(freqS1)
            print(freqS2)
            if freqS1 == freqS2:
                return True
            r += 1
            if r < len(s2):
                freqS2[s2[r]] = freqS2.get(s2[r], 0) + 1
            freqS2[s2[l]] -= 1
            if freqS2[s2[l]] == 0:
                freqS2.pop(s2[l])
            l += 1
        
        return False