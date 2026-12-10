class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        n=len(nums) 
        left=0 
        ct=0 
        ans=0
        res=0
        for right in range(n):
            if nums[right]%2!=0:
                ct+=1 
                ans=0
            while ct==k:
                if nums[left]%2!=0:
                    ct-=1 
                ans+=1 
                left+=1 
            res+=ans
        return res

                