class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        counts = {0:1}
        pref = 0
        res = 0

        for num in nums:
            pref += num
            rem = pref % k

            res += counts.get(rem, 0)
            counts[rem] = 1+ counts.get(rem, 0)

        return res