class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1 = dict()
        for idx, num in enumerate(nums):
            dict1[num] = idx

        for idx, num in enumerate(nums):
            if dict1[target-num]:
                return [idx, dict1[target-num]]

        print(dict1)