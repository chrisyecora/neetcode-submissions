class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        def find(l, r):
            while l <= r:
                m = (l + r) // 2
                if nums[m] < target:
                    l = m + 1
                elif nums[m] > target:
                    r = m - 1
                else:
                    return m
            return -1
        
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m

        if target < nums[0]:
            l = r
            r = len(nums) - 1
        elif target > nums[0]:
            l = 0
            r = (len(nums) - 1) if r == 0 else (r - 1)

        else:
            return 0
        return find(l, r)


[1, 2, 3, 4]