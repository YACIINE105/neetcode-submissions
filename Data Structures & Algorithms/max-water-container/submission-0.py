class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        left, right = 0,n-1 
        area = 0
        while left<=right:
            height = min(heights[left], heights[right])
            area = max(area, (right-left) * height)
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
        return area
