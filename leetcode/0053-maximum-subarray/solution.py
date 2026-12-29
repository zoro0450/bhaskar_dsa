class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        best_ending = nums[0]

        result = nums[0]

        for i in range(1, n):
            value_1 = best_ending + nums[i]
            value_2 = nums[i]

            best_ending = max(value_1, value_2)
            result = max(result, best_ending)
        return result
