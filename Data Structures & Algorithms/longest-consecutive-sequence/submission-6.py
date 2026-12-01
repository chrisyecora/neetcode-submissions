class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        exists = {}
        for num in nums:
            exists[num] = num
        
        longest = 0
        for num in exists:
            if num - 1 not in exists:
                curr = num
                length = 1
                while curr + 1 in exists:
                    length += 1
                    curr = curr + 1
                longest = max(longest, length)
            
        
        return longest
            