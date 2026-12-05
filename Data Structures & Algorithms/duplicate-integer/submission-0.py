class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numCount = {}
        for i in nums:
            if i in numCount:
                return True
            else:
                numCount[i] = True
        
        return False

         