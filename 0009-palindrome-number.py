class Solution:
    def isPalindrome(self, x: int) -> bool:
        y = str(x)

        reversedy = y[::-1]

        if y == reversedy:
            return True
        return False