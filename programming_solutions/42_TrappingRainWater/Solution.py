from typing import List

class Solution:
    def filter_left_and_right(self, height: List[int]) -> List[int]:
        number_of_positions = len(height)
        actual_left = 0
        actual_right = number_of_positions - 1
        for i in range(1, number_of_positions):
            if height[i] >= height[i - 1]:
                actual_left += 1
            else:
                break

        for i in range(number_of_positions - 1, 0, -1):
            if height[i - 1] > height[i]:
                actual_right -= 1
            else:
                break

        return height[actual_left:actual_right + 1]
    
    def trap(self, height: List[int]) -> int:
        height = self.filter_left_and_right(height)
        if not height:
            return 0
        
        # Start
        total_trapped_water = 0
        trapped_area_solid_volume = 0
        i = 0
        number_of_positions = len(height)
        while i < number_of_positions:
            h = height[i]
            trapped_area_solid_volume = h
           
            # Find next position with height >= h
            max_height_ahead = 0
            water_trapped_at = -1
            for j in range(i + 1, number_of_positions):
                height_ahead = height[j]
                if height_ahead >= max_height_ahead:
                    max_height_ahead = height_ahead
                if height_ahead >= h:
                    water_trapped_at = j
                    trapped_area_solid_volume += h
                    break
                trapped_area_solid_volume += height_ahead

            # If no such position, continue to next position
            if water_trapped_at == -1:
                if i < number_of_positions - 1:
                    height[i] = max_height_ahead
                    continue
                else:
                    return total_trapped_water

            # Update trapped water at current position
            total_trapped_water += h * (water_trapped_at - i + 1) - trapped_area_solid_volume

            # Reset
            i = water_trapped_at

            
        return total_trapped_water
        