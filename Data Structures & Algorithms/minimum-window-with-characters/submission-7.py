class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freqS = {}
        freqT = Counter(t)
        l = 0
        r = 0
        shortestLen = 9999999999
        subs = ""
        have = 0
        need = len(freqT)

        while r < len(s):
            freqS[s[r]] = freqS.get(s[r], 0 ) + 1
            if s[r] in freqT and freqS[s[r]] == freqT[s[r]]:
                have += 1

            if have == need and r - l + 1 < shortestLen:
                shortestLen = r- l + 1
                subs = ""
                subs = s[l:r + 1]

            while have == need:
                freqS[s[l]] -= 1
                if s[l] in freqT and freqS[s[l]] < freqT[s[l]]:
                    have -= 1

                l += 1
            
                if have == need and r - l + 1 < shortestLen:
                    shortestLen = r - l + 1
                    subs = ""
                    subs = s[l : r + 1]
            r += 1

        return subs