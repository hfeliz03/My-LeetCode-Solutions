class Solution:
    def replaceDigits(self, s: str) -> str:
        # letterToIndex = {chr(97 + i): i + 1 for i in range(26)}
        # print(letterToIndex)
        res = s[0]
        for i in range(1, len(s)):
            if i % 2 == 1:
                res += str(chr(ord(s[i-1]) + int(s[i]))) 
            else:
                res += s[i]
        return res