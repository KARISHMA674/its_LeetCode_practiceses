class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        def sum_subarray_max():
            stack = []
            total = 0
            for i in range(n + 1):
                curr = nums[i] if i < n else float('inf')
                while stack and nums[stack[-1]] <= curr:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        def sum_subarray_min():
            stack = []
            total = 0
            for i in range(n + 1):
                curr = nums[i] if i < n else float('-inf')
                while stack and nums[stack[-1]] >= curr:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        return sum_subarray_max() - sum_subarray_min()
