class Solution:
    def maxArea(self, heights: List[int]) -> int: # [1,7,2,5,4,7,3,6]
        # initiation
        # 2 pointers
        start_index = 0
        end_index = len(heights) - 1 # 6 -> 5
        max_volume = 0

        # iteration
        while end_index > start_index: # 6 > 0 --> 5 > 0
            width = end_index - start_index # 6
            volume = width * min(heights[end_index], heights[start_index]) # 6 * 1
            if max_volume < volume:
                max_volume = volume # 6

            if heights[end_index] > heights[start_index]:
                start_index += 1
            else:
                end_index -= 1 # 6 -> 5

        return max_volume


test_1 = [1,7,2,5,4,7,3,6]
print(Solution().maxArea(test_1))  # Output: True

