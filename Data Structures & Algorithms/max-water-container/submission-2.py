class Solution:
    def maxArea(self, heights: List[int]) -> int:
        current = 0

        left = 0
        right = len(heights) - 1
        while left < right:
            if current < (right - left) * min(heights[left], heights[right]):
                current = (right - left) * min(heights[left], heights[right])

            if heights[left] > heights[right]:
                right = right - 1
            elif heights[left] < heights[right]:
                left = left + 1
            else:
                left = left + 1
                right = right - 1
        return current
                