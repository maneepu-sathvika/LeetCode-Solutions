class Solution(object):
    def climbStairs(self, n):
        if n==1:
            return 1
        if n==2:
            return 2 
        perv2=1
        perv1=2
        for i in range(3,n+1):
            current=perv1+perv2
            perv2,perv1=perv1,current 
        return perv1
        