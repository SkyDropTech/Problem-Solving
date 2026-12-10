class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def atMost(k):
            n=len(nums) 
            left=0 
            ct=0 
            ans=0
            for right in range(n):
                if nums[right]%2!=0:
                    ct+=1 
                while ct>k:
                    if nums[left]%2!=0:
                        ct-=1 
                    left+=1 
                ans+=right-left+1 
            return ans
        return atMost(k) - atMost(k - 1)

                