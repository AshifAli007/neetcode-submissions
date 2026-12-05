class Solution:
    def findMin(self, nums: List[int]) -> int:
        minVal = nums[0]
        i, j = 0, 1
        while j<len(nums)-1:
            if(nums[j]<nums[i]):
                return nums[j]
            else:
                i += 1
                j +=1

        return minVal  