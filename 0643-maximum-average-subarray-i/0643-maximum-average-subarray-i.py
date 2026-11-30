class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        i=0
        total=0
        max_avg=float('-inf')
        for j in range(len(nums)):
            total+=nums[j]
            if j-i+1==k:
                max_avg=max(max_avg , total/float(k))
                total-=nums[i]
                i+=1
        return max_avg
