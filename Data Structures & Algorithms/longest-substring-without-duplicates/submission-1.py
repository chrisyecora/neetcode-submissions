class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window
        # grow to the right while valid, 
        # once invalid, shrink from left until valid again
        # keep track of maxLen each step with max(maxLen, currLen)

        maxLen = 0
        seen = set()
        l = 0
        r = 0
        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            maxLen = max(maxLen, (r - l + 1))
            r += 1

        return maxLen
