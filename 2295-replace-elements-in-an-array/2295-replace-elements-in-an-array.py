class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        freq={}
        for i in range(len(nums)):
            freq[nums[i]]=i
        for operation in operations:
            n=freq[operation[0]]
            nums[n]=operation[1]
            freq[operation[1]]=n
            del freq[operation[0]]
        return nums
