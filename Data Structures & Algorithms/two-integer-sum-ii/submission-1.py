class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
#         Because the array is sorted, we can use two pointers to adjust the sum efficiently.
# If the current sum is too big, moving the right pointer left makes the sum smaller.
# If the sum is too small, moving the left pointer right makes the sum larger.
# This lets us quickly close in on the target without checking every pair.

        while i != j:
            sum1 = numbers[i] + numbers[j]
            if sum1 == target:
                return [i+1, j+1]
            
            if sum1>target:
                j -=1
            else:
                i += 1
