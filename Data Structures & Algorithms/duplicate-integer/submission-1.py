class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict = defaultdict(bool)

        for i in range(len(nums)):
            if dict[nums[i]]:
                return True
            else:
                dict[nums[i]] = True
        
        return False