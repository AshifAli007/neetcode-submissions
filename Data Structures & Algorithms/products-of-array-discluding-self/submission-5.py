class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = 1

        for i in nums:
            totalProduct *= i
        
        result = []

        for i in nums:
            result.append(int(totalProduct/i))
        
        return result