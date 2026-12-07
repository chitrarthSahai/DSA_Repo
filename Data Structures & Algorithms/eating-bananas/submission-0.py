class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # The idea is to realize the upper bound of the solution and then apply binary search to solve for the minimum. The maximum speed with which koko can finish up the pile is the largest pile, also with h always greater than number of piles, we can safely say the maximum speed k to eat under h hour is the largest element of the pile. The minimum can be found using binary search over 1 to maximum k. The condition that satisfies a search is sum of ceil(x/k) for a pile with x bananas, that gives us time to finish all piles should be less than h. We need to find the first element that does not satisfy it.

        def speed_calc(p: List[int], speed: int):
            hours = [math.ceil(pile/speed) for pile in p]

            return sum(hours)

        L, R = 1, max(piles)
        result = R
        while L <= R:
            mid = (L + R) // 2

            speed = speed_calc(piles, mid)

            #any speed less than h is valid one, so record it as result and keep on finding the minimum which would be when L reaches R
            if speed <= h:
                result = mid
                R = mid - 1

            else:
                L = mid + 1

        return result