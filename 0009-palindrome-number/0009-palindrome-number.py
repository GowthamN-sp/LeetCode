class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x<0:
            return False
        n=x
        rev=0
        while x!=0:
            l=x%10
            rev=rev*10+l
            x//=10
        if n==rev:
            return True
        else:
            return False

        