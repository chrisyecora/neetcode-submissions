class Solution:
    def maxArea(self, heights: List[int]) -> int:
        mxArea = 0
        l = 0
        r = len(heights) - 1
        while l < r: 
            # take current area
            area = (r - l) * min(heights[l], heights[r])
            mxArea = max(mxArea, area)

            # figure out which way to go
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return mxArea
        