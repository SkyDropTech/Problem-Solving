class Solution:
    def sumOddLengthSubarrays(self, nums: list[int]) -> int:
        n=len(nums) 
        left=0 
        suum=0
        while left<n:
            right=left
            while right<n:
                ans=nums[left:right+1] 
                if len(ans)%2!=0:
                    suum+=sum(ans)
                right+=1 
            left+=1
        return suum