class Solution(object):
    def isPalindrome(self, x):
        pal=str(x)
        if (pal==pal[::-1]):
            return True 
        else:
            return False
        