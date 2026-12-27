class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def find(i, curr, target):
            if i >= len(nums) or target < 0:
                return
            
            if target == 0:
                res.append(curr[:])
            
            for j in range(i, len(nums)):
                find(j, curr+[nums[j]], target-nums[j])

        find(0, [], target)
        return res