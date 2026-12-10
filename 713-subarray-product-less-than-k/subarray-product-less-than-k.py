class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        n=len(nums)
        if k<=1:
            return 0 
        
        left=0
        ct=0
        ans=1
        for right in range(n):
            ans*=nums[right] 
            while ans>=k:
                ans//=nums[left] 
                left+=1 
            ct+=right-left+1 
        return ct
        