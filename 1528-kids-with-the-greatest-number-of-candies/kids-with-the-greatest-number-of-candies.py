class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        tot = 0
        result=[]

        high = max(candies)
        for i in candies:
            tot = i+extraCandies
            if  high <= tot:
                result.append (True) 
            else:
                result.append (False)
        return result
