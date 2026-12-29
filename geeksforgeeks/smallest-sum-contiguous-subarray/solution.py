class Solution:
    def minSubarraySum(self, arr: list[int]) -> int:
        # code here
        n = len(arr)

        best_ending = arr[0]

        result = arr[0]

        for i in range(1, n):
            value_1 = best_ending + arr[i]
            value_2 = arr[i]

            best_ending = min(value_1, value_2)
            result = min(result, best_ending)
        return result
