class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        s = str(n)
        count = 0

        for ch in s:
            digit = int(ch)
            fact = 1

            for i in range(1, digit+1):
                fact = fact * i

            count += fact

        if sorted(s) == sorted(str(count)):
            return True
        else:
            return False

        