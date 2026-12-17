class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product=1
        total=0
        while n>0:
            d=n%10
            product=product*d
            total =total+d
            n=n//10
        return product-total