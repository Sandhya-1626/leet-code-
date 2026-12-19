class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=""
        for w in words:
            res= res+w
            if s==res:
                return True
        else:
            return False