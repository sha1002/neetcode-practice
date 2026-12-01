class Solution:

    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # Pair position and speed together, then sort by starting position in descending order
        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        for pos, spd in cars:
            # Time taken to reach the target
            time = (target - pos) / spd

            # If the current car takes longer than the fleet ahead of it,
            # it creates a new fleet. Otherwise, it catches up and joins the fleet ahead.
            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)