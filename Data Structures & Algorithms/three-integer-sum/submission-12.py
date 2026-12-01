class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        seen_as_first = set()
        for i in range(len(nums)):
            if nums[i] in seen_as_first:
                # print(f'{nums[i]} alr seen_as_first')
                continue
            seen_as_first.add(nums[i])

            l = i + 1
            r = len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else: 
                    ans.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                    # print("answer found")

        return ans
