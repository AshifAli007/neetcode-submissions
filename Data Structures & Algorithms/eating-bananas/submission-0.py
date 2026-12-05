class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # [1, 4, 3, 2]

        left, right = 1, max(piles)
        while left <= right:
            k = (left + right) // 2
            hour = 0
            for p in piles:
                hour += math.ceil(float(p)/k)
            
            if hour <= h:
                res = k
                right = k - 1
            else:
                left = k + 1
        
        return res
