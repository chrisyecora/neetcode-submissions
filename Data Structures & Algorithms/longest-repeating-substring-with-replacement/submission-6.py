class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        longest = 0
        l = 0
        maxF = 0
        for r in range(len(s)):
            d[s[r]] = 1 + d.get(s[r], 0)
            maxF = max(maxF, d[s[r]])

            while (r - l + 1) - maxF > k:
                d[s[l]] -= 1
                l += 1

            longest = max(longest, (r - l + 1))

        return longest