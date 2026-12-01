class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1

        max_water = 0

        while left < right:
            width = right - left

            h = min(heights[left],heights[right])

            area = width * h

            max_water = max(max_water,area)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return max_water



# class Solution:
#     def maxArea(self, heights: List[int]) -> int:
#         max_water = 0

#         for i in range(len(heights)):
#             for j in range(i+1,len(heights)):
                
#                 width = j-i

#                 h = min(heights[i],heights[j])    

#                 area = width * h

#                 max_water = max(max_water,area)
#         return max_water

    