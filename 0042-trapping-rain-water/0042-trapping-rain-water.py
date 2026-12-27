class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        n=len(height)
        lmax=[0]*n
        rmax=[0]*n
        lmax[0]=height[0]
        rmax[n-1]=height[n-1]
        for i in range(1,n):
            lmax[i]=max(height[i],lmax[i-1])
        for i in range(n-2,-1,-1):
            rmax[i]=max(height[i],rmax[i+1])
        res=0
        for i in range(n):
            res+=min(lmax[i],rmax[i])-height[i]
        return res