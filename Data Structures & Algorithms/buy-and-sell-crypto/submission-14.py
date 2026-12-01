class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy_p = prices[0]
        for i in range(1, len(prices)) :
            if prices[i] < buy_p:
                buy_p = prices[i]
            max_profit = max(max_profit, prices[i] - buy_p)
        return max_profit            

