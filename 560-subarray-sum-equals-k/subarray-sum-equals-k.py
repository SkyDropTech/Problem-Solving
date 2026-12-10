class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n=len(nums) 
        ct=0 
        freq={0:1}
        suum=0 
        for num in nums:
            suum+=num 
            prev=suum-k 
            if prev in freq:
                ct+=freq[prev] 
            freq[suum]=freq.get(suum,0)+1
        return ct



