class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = {}
        for num in nums:
            if num not in count:
                count[num] = 1
            else:
                count[num] += 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)
        output = []
        a = k
        for i in range(len(buckets)-1,0,-1):
            if a == 0:
                return output
            if a < len(buckets[i]):
                output.extend(buckets[i][:a])
                return output
            else:
                output.extend(buckets[i])
                a -= len(buckets[i])
        return output
