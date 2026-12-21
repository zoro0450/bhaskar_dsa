class Solution:
    def largest(self, arr):
        # code here
        max = -float('inf')
        n = len(arr)
        
        for i in range(n):
            if (arr[i] > max):
                max = arr[i]
                
        return max
