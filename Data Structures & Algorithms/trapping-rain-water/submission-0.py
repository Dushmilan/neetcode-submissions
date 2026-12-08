class Solution:
    def trap(self, height: List[int]) -> int:
        start = 0
        end = 0
        max_height = 0
        total_water = 0

        """
        iterate thorugh the list and find walls. Water can be only trapped within two walls.
        What we can do is make start in the first wall. then make end ans the next biger wall than start. 
        then we can find the water inside that well. then make the start = end then iterate after
        """

        while start < len(height):
            end = start + 1
            max_height = 0
            while end < len(height):
                if height[end] >= height[start]:
                    break
                if height[end] > max_height:
                    max_height = height[end]
                end += 1

            if end == len(height):
                # we have reached the end of the list. we need to find the max wall from the right side.
                end = start + 1
                while end < len(height):
                    if height[end] >= max_height:
                        break
                    end += 1

            if end == len(height):
                break

            # now we have start and end walls. we can find the water trapped between them.
            for i in range(start + 1, end):
                total_water += min(height[start], height[end]) - height[i]

            start = end
        return total_water
    