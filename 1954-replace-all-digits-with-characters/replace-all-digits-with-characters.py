class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = []

        for i, ch in enumerate(s):
            if i % 2 == 0: ans.append(ch)
            else: 
                shifted = chr(int(ch) + ord(s[i -1]))
                ans.append(shifted)

        return ''.join(ans)
                

        