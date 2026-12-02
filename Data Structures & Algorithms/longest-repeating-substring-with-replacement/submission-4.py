class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        longest = 0
        l = 0
        r = 0

        while r < len(s):
            # grow
            d[s[r]] = 1 + d.get(s[r], 0)

            # shrink until valid
            while sum(d.values()) - max(d.values()) > k:
                d[s[l]] -= 1
                if d[s[l]] == 0:
                    del d[s[l]]
                l += 1
            
            # count
            longest = max(longest, (r - l + 1))
            r += 1

        return longest