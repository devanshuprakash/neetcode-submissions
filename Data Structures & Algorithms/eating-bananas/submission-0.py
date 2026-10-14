import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        
        while left <= right:
            mid = (left + right) // 2
            ans = 0
            
            # Calculate total hours needed at speed 'mid'
            for i in piles:
                # (i + mid - 1) // mid is the integer equivalent of math.ceil(i / mid)
                # It is much faster and avoids floating-point inaccuracies
                ans += (i + mid - 1) // mid  
                
            if ans <= h:
                # This speed works, but we want to see if a SLOWER speed also works
                right = mid - 1
            else:
                # This speed is too slow, Koko needs to eat FASTER
                left = mid + 1
                
        # When the loop finishes, 'left' points to the minimum valid speed
        return left