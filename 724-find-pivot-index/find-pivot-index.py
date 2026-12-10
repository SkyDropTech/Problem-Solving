class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n=len(nums) 
        i=0 
        suum=sum(nums)
        while i<n:
            suum1=sum(nums[:i])
            suum2=sum(nums[i+1:])
            if suum1==suum2:
                return i
                break 
            i+=1
        return -1
            
        