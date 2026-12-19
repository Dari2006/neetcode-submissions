class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minBuy = prices[0]

        for sell in prices:
            if sell - minBuy > profit:
                profit = sell - minBuy
            if sell < minBuy:
                minBuy = sell 
        if profit < 0:
            return 0
        return profit