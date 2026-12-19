class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower= s.lower()
        space= ""
        for ch in lower:
            if ch.isalnum():
                space +=ch
        rev = space[::-1]
        if rev == space:
            return True
        else: 
            return False


    


            

        