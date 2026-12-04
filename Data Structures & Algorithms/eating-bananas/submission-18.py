class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def calcHours(s):
            hours = 0
            for bananas in piles:
                hours += (bananas + s - 1) // s
            
            return hours
        
        minSpeed = 1
        maxSpeed = max(piles)
        perfectSpeed = maxSpeed
        while minSpeed < maxSpeed:
            currSpeed = (maxSpeed + minSpeed) // 2
            if calcHours(currSpeed) <= h:
                perfectSpeed = currSpeed
                maxSpeed = currSpeed
            else:
                minSpeed = currSpeed + 1
            
        return perfectSpeed