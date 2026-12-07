class Solution:
    def findMin(self, nums: List[int]) -> int:
        # finding the rotation point
        # if middle is greater than the left,
        # then that side is sorted
        # so we want to throw that side out and continue on the other
        # else, the rotation point is inside the left portion, so we
        # continue our search there

        l, r = 0, len(nums) - 1

        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                # somewhere between m and r things descended, rotaion must be there
                l = m + 1
            else:
                # min number must be at or to the left of m
                r = m
        return nums[r]