class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        s.sort()
        g.sort()
        a=len(s)
        b=len(g)
        l=0
        r=0
        while(l<a and r<b):
            if(g[r]<=s[l]):
                r=r+1
            l=l+1
        return r

        