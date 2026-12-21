class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdic = {}
        tdic = {}
        if len(s) != len(t):
            return False
        for letter in s:
            if letter not in sdic:
                sdic[letter] = 1
            else:
                sdic[letter] = sdic[letter] + 1
        for letter in t:
            if letter not in tdic:
                tdic[letter] = 1
            else:
                tdic[letter] = tdic[letter] + 1
        return sdic == tdic
