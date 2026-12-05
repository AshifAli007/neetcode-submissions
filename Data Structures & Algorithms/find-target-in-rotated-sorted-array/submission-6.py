class Solution:
    def search(self, arr: List[int], target: int) -> int:
        
        # you have to find which sorted part the target exists in 
        left = 0
        right = len(arr) - 1

        while left <= right:
            mid = (left + right) // 2

            if arr[mid] == target:
                return mid
            if arr[left] <= arr[mid]:
                if arr[left] <= target and target <= arr[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if arr[mid] <= target and target <= arr[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1
            