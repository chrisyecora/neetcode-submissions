class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def find(target):
            # always returns the non-inclusive end
            l = 0
            r = len(nums1) - 1
            while l < r:
                m = (l + r) // 2
                if nums1[m] > target:
                    r = m - 1
                elif nums1[m] < target:
                    l = m + 1
                else:
                    return m
            
            if nums1[l] > target:
                return l
            else:
                return l + 1


        l = 0
        nums3 = []
        if not nums1:
            nums3 = nums2
        elif not nums2:
            nums3 = nums1
        else:
            for num in nums2:
                pos = find(num)
                print(f'adding nums1[{l}:{pos}] to nums3 then {num}')
                nums3 += nums1[l:pos]
                nums3.append(num)
                l = pos
                print(f'l is now {l}')
            
            # add rest of nums1
            nums3 += nums1[pos:]
            

        print(nums3)
        length = len(nums3)
        if length % 2 == 1:
            return nums3[length // 2]
        else:
            middle = length // 2
            return float((nums3[middle - 1] + nums3[middle]) / 2) 