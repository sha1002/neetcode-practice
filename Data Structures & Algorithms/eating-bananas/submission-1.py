import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        ans = high

        while low <= high:
            mid = (low + high) // 2

            total_hrs = sum(math.ceil(pile / mid) for pile in piles)

            if total_hrs <= h:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans