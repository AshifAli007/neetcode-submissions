class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        maxWater = 0
        i = 0
        j = len(heights) - 1
        while i < j:
            area = (j - i) * min(heights[i], heights[j])
            maxWater = max(area, maxWater)
            
            if heights[i] > heights[j]:
                j -= 1
            else:
                i += 1

        return maxWater