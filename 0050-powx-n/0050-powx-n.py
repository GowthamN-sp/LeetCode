class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        result=1.0
        negative=n<0
        n = abs(n)
        while n>0:
            if n%2==1:
                result *= x
            x= x*x
            n//=2
        if negative:
            return 1/result

        return result