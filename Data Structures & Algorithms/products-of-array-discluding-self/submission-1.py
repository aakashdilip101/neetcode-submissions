class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1] * len(nums)
        suf = [1] * len(nums)
        output = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                continue
            
            pre[i] = pre[i - 1] * nums[i - 1]
        
        for i in reversed(range(len(nums))):
            if i == len(nums) - 1:
                continue
            
            suf[i] = suf[i + 1] * nums[i + 1]
        
        for i in range(len(nums)):
            output[i] = pre[i] * suf[i]
        
        return output
        