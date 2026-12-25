class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = float("-inf")
        curr = prices[0]

        for price in prices:
            res = max(res, price-curr)
            curr = min(curr, price)

        return res