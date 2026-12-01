# Last updated: 2026-12-01, 6:34:40 p.m.
class Solution(object):
    def maxArea(self, height):
        
        left = 0
        right = len(height) - 1
        max_water = 0
            
        while left < right:
            
            smaller = min(height[left], height[right])

            water = (right - left) * (smaller)
            
            if water > max_water:
                max_water = water

            if (smaller == height[left]):
                left += 1
            else:
                right -= 1

        return max_water
                