class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        substring = set()

        l = 0
        r = 0
       
        while l <= r and r < len(s):
            if s[r] not in substring:
                substring.add(s[r])

                if r - l + 1 > longest:
                    longest = r - l + 1

                r += 1
                
            else:
                while s[r] in substring and l <= r:
                    substring.remove(s[l])
                    l += 1
            
                currLen = r - l + 1
                if currLen > longest:
                    longest = currLen
            

        return longest