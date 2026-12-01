class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [0] * len(nums)
        curr = 1
        for i in range(len(nums)):
            pre[i] = curr
            curr *= nums[i]

        post = [0] * len(nums)
        curr = 1
        for i in range(len(nums) - 1, -1, -1):
            post[i] = curr
            curr *= nums[i]

        ans = []
        for i in range(len(nums)):
            ans.append(pre[i] * post[i])

        return ans

        