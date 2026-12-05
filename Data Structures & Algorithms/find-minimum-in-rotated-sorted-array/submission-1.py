class Solution:
    def findMin(self, nums: List[int]) -> int:
        minVal = nums[0]
        i, j = 0, 1
        while j<len(nums):
            print(nums[j], nums[i])
            if(nums[j]<nums[i]):
                print(nums[j])
                return nums[j]
            else:
                i += 1
                j +=1
        return minVal  