class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        i = 0
        nums.sort()
        result = []
        for idx, num in enumerate(nums):
            if num > 0:
                break
            l = idx+1
            r = len(nums) - 1

            while l < r:
                sum = nums[idx] + nums[l] + nums[r]
                if sum == 0:
                    if [num, nums[l], nums[r]] not in result:
                        result.append([num, nums[l], nums[r]])
                    l+=1
                    r-=1
                elif sum < 0:
                    l += 1
                else:
                    r -= 1
        
        print(result)
        return result
