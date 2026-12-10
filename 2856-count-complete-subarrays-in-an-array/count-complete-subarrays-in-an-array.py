class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        n=len(nums) 
        seen=set(nums) 
        ct=0

        for left in range(n):
            curr=set() 
            for right in range(left,n):
                curr.add(nums[right]) 
                if curr==seen:
                    ct+=n-right
                    break 
        return ct

