class Solution(object):
    def maxPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        def gcd(a, b):
            a = abs(a)
            b = abs(b)
            while b!=0:
                a,b=b,a%b
            return a
        ans=1
        for i in range(len(points)):
            d={}
            for j in range(i+1,len(points)):
                dx=points[j][0]-points[i][0]
                dy=points[j][1]-points[i][1]
                if dx==0:
                    slope=(1,0)
                elif dy==0:
                    slope=(0,1)
                else:
                    g=gcd(dx,dy)
                    dx//=g
                    dy//=g
                    if dx<0:
                        dx=-dx
                        dy=-dy
                    slope=(dx,dy)
                if slope in d:
                    d[slope]+=1
                else:
                    d[slope]=1
                ans=max(ans,d[slope]+1)
        return ans