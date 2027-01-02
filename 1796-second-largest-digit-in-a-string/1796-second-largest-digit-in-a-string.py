class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=[]
        for i in s:
            if i.isdigit():
                l.append(int(i))
        n=len(l)
        large=-1
        second_largest=-1
        for i in range(n):
            if l[i]>large:
                second_largest=large
                large=l[i]
            elif l[i]>second_largest and l[i]!=large:
                second_largest=l[i]
        return second_largest
