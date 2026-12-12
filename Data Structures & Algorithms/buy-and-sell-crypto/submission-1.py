class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max_profit = 0
        # for i in range(len(prices)):
        #     for j in range(i+1, len(prices)):
        #         profit = prices[j] - prices[i]
        #         if (max_profit < profit):
        #             max_profit = profit

        max_profit = 0
        left = 0
        right = 0
        while (right <= len(prices) - 1):
            if (prices[right] < prices[left]):
                left = right
            else:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)

            right+=1
            

        return max_profit

        
        