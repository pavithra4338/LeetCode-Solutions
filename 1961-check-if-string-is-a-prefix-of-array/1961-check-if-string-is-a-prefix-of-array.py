class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        word=""
        for i in words:
            word+=i
            if word==s:
                return True
        return False