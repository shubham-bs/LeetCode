class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        for i in range(len(shifts) -2, -1, -1): 
            shifts[i] += shifts[i +1]

        ans = []

        for char, shift in zip(s, shifts):
            newChar = chr((ord(char) -ord('a') + shift) % 26 + ord('a'))
            ans.append(newChar)

        return ''.join(ans)      
        