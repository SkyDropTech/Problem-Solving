class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        max_sum=0 
        min_sum=0
        ans=float("-inf") 
        for num in nums:
            max_sum=max(num,num+max_sum)
            min_sum=min(num,num+min_sum)
            ans=max(max_sum,abs(min_sum),ans)
        return ans
