class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        if nums.count(0) >= 2:
            return [0] * len(nums)
            
        res1 = [1] * len(nums)

        prefix = 1

        for i in range(len(nums)):
            res1[i] = prefix
            prefix *= nums[i]
        
        res2 = [1] * len(nums)

        suffix = 1
        for i in range(len(nums) -1, -1, -1):
            res2[i] = suffix
            suffix *= nums[i]
        
        res = [x * y for x, y in zip(res1, res2)]
        return res