class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums) + 1)]
        d = {}
        for n in nums:
            d[n] = 1 + d.get(n, 0)

        for num, frequency in d.items():
            freq[frequency].append(num)
        
        ans = []
        for i in range(len(freq) - 1, -1, -1):
            for num in freq[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans
