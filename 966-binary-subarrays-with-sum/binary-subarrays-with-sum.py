class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        n=len(nums)
        def AtMost(k):
            if k<0:
                return 0
            left=0 
            suum=0 
            ans=0
            
            for right in range(n):
                suum+=nums[right] 
                while suum>k:
                    suum-=nums[left] 
                    left+=1 
                ans+=right-left+1 
            return ans 
        return AtMost(goal)-AtMost(goal-1)

                

                
