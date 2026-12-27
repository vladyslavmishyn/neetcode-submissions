class Solution:
    def isPalindrome(self, s: str) -> bool:
        sentence = list(s)
        cleaned = "".join(c.lower() for c in sentence if c.isalnum())
        reverse = cleaned[::-1]


        if cleaned == reverse:
            return True
        else:
            return False
