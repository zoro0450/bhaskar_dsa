class Solution(object):
    def maxAbsoluteSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        bestEnding = nums[0]
        maxEnd = nums[0]
        minEnd = nums[0]
        res = abs(nums[0])

        for i in range(1, n):
            v1 = nums[i]
            v2 = maxEnd + nums[i]
            v3 = minEnd + nums[i]

            maxEnd = max(v1, v2, v3)
            minEnd = min(v1, v2, v3)

            res = max(res, abs(maxEnd), abs(minEnd))

        return res
