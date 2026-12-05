class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0 
        r = len(heights) - 1
        max_area = 0
        while l < r:
            area = 0
            area = (r - l) * min(heights[r], heights[l])
            max_area = max(area, max_area)
            if heights[r] > heights[l]:
                l += 1
            else:
                r -= 1
        
        return max_area