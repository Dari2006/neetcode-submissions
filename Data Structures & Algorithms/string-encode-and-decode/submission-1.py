class Solution:

    def encode(self, strs: List[str]) -> str:
        res = "" # result is empty string initially

        for s in strs:
            res = res + str(len(s)) + "#" + s  # encode
   
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        curr = 0
        length = ""
        print(s)
        while curr < len(s):
            if s[curr] == "#": # finished reading size
                print(length)
                l = int(length)
                print(l)
                string = "" # the string we are building
                for i in range(0, l):
                    string = string + s[curr + i + 1]

                res.append(string)
                print(string)
                length = "" # reset length for next string
                curr = curr + l

            else:
                length = length + s[curr]

            curr = curr + 1 
        
        return res
