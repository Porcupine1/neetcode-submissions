class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1 for _ in range(len(nums))]
        pre = 1

        for i in range(len(nums)):
            res[i] = pre
            pre *= nums[i]

        pre = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= pre
            pre *= nums[i]

        return res