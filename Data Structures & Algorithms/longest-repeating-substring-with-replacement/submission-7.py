class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {i:0 for i in s}
        l = 0
        r = 0
        
        maxLen = 0

        while r < len(s):
            freq[s[r]] = freq.get(s[r], 0) + 1

            mostFreq = max(freq, key = freq.get)
                
            while (r - l + 1) - freq[mostFreq] > k:
                freq[s[l]] -= 1
                l += 1
                mostFreq = max(freq, key = freq.get)

           
            maxLen = max(maxLen, r - l + 1)
            r += 1
        return maxLen