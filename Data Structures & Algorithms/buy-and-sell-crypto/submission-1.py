class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        max_profit = 0
        while r<len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                max_profit = max(max_profit,profit)
            else:
                l=r
            r += 1
        return max_profit


# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         max_profit = 0
#         for i in range(len(prices)):
#             for j in range(i+1,len(prices)):
#                 profit = prices[j] - prices[i]
#                 max_profit = max(max_profit,profit)
#         return max_profit
