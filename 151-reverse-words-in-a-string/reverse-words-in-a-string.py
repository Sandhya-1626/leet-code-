class Solution:
    def reverseWords(self, s: str) -> str:
     rev=s.split()
     word= rev[::-1]
     return " ".join(word)



