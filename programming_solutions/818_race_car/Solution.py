from collections import deque

class Solution:
    def racecar(self, target: int) -> int:
        if target == 0:
            return 0

        queue = deque([(0, 1, 0)])
        visited = {(0, 1)}
        min_position, max_position = (
            (-target, 2 * target) if target > 0 else (2 * target, -target)
        )

        while queue:
            position, speed, distance = queue.popleft()
            if position == target:
                return distance

            next_states = (
                (position + speed, speed * 2),
                (position, -1 if speed > 0 else 1),
            )
            for next_position, next_speed in next_states:
                state = (next_position, next_speed)
                if (
                    min_position <= next_position <= max_position
                    and state not in visited
                ):
                    visited.add(state)
                    queue.append((next_position, next_speed, distance + 1))

        raise ValueError("target is outside the searchable position range")