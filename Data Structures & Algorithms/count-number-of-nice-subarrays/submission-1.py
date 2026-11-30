from collections import deque

class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        oddStack = deque()
        res = 0
        l = 0

        for r in range(len(nums)):
            if nums[r] % 2 == 1:
                oddStack.append(r)
                if len(oddStack) > k:
                    l = oddStack.popleft()+1


            if len(oddStack) == k:
                res += oddStack[0] - l + 1

        return res
