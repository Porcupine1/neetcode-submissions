class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_mp = set(nums)
        res = 0

        for num in nums_mp:
            if num - 1 not in nums_mp:
                curr = num
                count = 0
                while curr in nums_mp:
                    count += 1
                    curr += 1

                res = max(res, count)

        return res