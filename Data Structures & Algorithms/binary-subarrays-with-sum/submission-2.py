from collections import deque

class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        pref = {0:1}
        curr = 0
        res = 0

        for r in range(len(nums)):
            curr += nums[r]

            res += pref.get(curr-goal, 0)
            pref[curr] = 1+pref.get(curr, 0)

        return res