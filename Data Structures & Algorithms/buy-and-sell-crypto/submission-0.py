class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp=0
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                dif=prices[j]-prices[i]
                if dif>mp:
                    mp=dif
        return mp
        