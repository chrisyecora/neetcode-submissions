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
        
        # find rotation point
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m

        print(f'min at {r}')

        # r == rotation point
        if target == nums[r]:
            return r

        # determine which side of array to bin search through
        if target < nums[0]:
            l = r
            r = len(nums) - 1
        elif target > nums[0]:
            l = 0
            if r != 0:
                r -= 1
            else:
                r = len(nums) - 1
        else:
            return 0
        print(f'running find({l}, {r})')
        return find(l, r)


[1, 2, 3, 4]