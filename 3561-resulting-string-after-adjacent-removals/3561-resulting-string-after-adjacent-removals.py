class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        res=[]
        for i in s:
            if res:
                diff=abs(ord(res[-1])-ord(i))
                if diff==1 or diff==25:
                    res.pop()
                    continue
            res.append(i)
        return "".join(res)