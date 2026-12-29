class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        min_end = nums[0]
        max_end = nums[0]
        result = nums[0]

        for i in range (1, n):

            value_1 = nums[i]
            min_value = min_end * nums[i]
            max_value = max_end * nums[i]

            max_end = max(value_1,max(min_value,max_value))
            min_end = min(value_1, min(min_value,max_value))

            result = max(result, max(max_end, min_end))
        
        return result
