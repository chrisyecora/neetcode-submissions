class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        longest = 0
        l = 0
        r = 0

        while r < len(s):
            d[s[r]] = 1 + d.get(s[r], 0)
            # print("growing", r, s[r], d[s[r]])
            # print("longest calc", longest, (r - l + 1))
            # print(d)

            while sum(d.values()) - max(d.values()) > k:
                # print("shrinking", l, s[l], d[s[l]])
                d[s[l]] -= 1
                if d[s[l]] == 0:
                    # print("deleting", l, s[l])
                    del d[s[l]]
                l += 1
            
            longest = max(longest, (r - l + 1))
            r += 1

        return longest