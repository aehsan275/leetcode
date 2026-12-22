class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        m = 0
        for num in s:
            count = 1
            if num - 1 not in s:
                while (num + count) in s:
                    count += 1
            m = max(m, count)
        return m
