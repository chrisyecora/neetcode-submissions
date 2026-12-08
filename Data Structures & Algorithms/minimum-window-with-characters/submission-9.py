class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d = {}
        for letter in t:
            d[letter] = 1 + d.get(letter, 0)

        shortest = float('inf')
        indices = (0, 0)
        l = 0
        for r in range(len(s)):
            # decrement required
            if s[r] in d:
                d[s[r]] -= 1
                # print(f"decrementing {s[r]} in d. Now it's {d[s[r]]}. l and r are {l, r}")


            while max(d.values()) <= 0:
                # save shorted substring
                if (r - l + 1) < shortest:
                    shortest = r - l + 1
                    indices = (l, r + 1)
                    # print(shortest, indices)

                # increment required
                if s[l] in d:
                    d[s[l]] += 1
                    # print(f"lost {s[l]}, adding back to d: {d}")
                l += 1

            # increment r
            r += 1

        return s[indices[0]:indices[1]] if shortest < float('inf') else ""