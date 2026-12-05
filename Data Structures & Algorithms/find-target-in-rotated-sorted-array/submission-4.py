class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0 
        right = len(nums) - 1

        index = -1

        while left <= right:
            mid = (left + right) // 2
            print(mid)
            if nums[mid] == target:
                return mid
            elif target < nums[mid] and target < nums[0]:
                left = mid + 1
                print(mid, 'here')
            else:
                right = mid - 1

        return index