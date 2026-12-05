class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = defaultdict(int)

        for i in range(len(nums)):
            if target - nums[i] in pairs:
                return [pairs[target-nums[i]], i]
            pairs[nums[i]] = i

        
        # pairs = defaultdict(int)

        # for index, num in enumerate(nums):
        #     if target - num in pairs:
        #         return [pairs[target-num], index]

        #     pairs[num] = index
            