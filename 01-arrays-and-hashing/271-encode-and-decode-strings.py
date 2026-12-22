class Solution:

    def encode(self, strs: List[str]) -> str:
        out = []
        for word in strs:
            out.append(str(len(word)) + "#" + word)
        return "".join(out)

    def decode(self, s: str) -> List[str]:
        strs = []
        index = 0
        while index < len(s):
            count = 0
            a = 0
            while s[index + a] != "#":
                count = (count * 10) + int(s[index+a])
                a += 1
            strs.append(s[index+len(str(count))+1:index+count+len(str(count))+1])
            index += count+len(str(count))+1
        return strs
