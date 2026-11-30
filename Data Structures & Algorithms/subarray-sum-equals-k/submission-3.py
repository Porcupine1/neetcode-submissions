class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefCounts = {0:1}
        pref = 0
        res = 0
        for num in nums:
            pref += num
            res += prefCounts.get(pref-k, 0)
            prefCounts[pref] = 1+ prefCounts.get(pref, 0)

        return res