class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}
        for string in strs:
            counts = [0] * 26
            for letter in string:
                counts[ord(letter) - 97] += 1
            t = tuple(counts)
            if t not in anagrams:
                anagrams[t] = [string]
            else:
                anagrams[t].append(string)
        return list(anagrams.values())
