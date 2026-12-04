class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def calcHours(s):
            hours = 0
            for bananas in piles:
                hours += math.ceil(bananas / s)
            
            return hours
        
        minSpeed = 1
        maxSpeed = max(piles)
        perfectSpeed = maxSpeed
        while minSpeed <= maxSpeed:
            currSpeed = minSpeed + ((maxSpeed - minSpeed) // 2)
            numHours = calcHours(currSpeed)
            if numHours > h:
                minSpeed = currSpeed + 1
            else:
                perfectSpeed = min(perfectSpeed, currSpeed)
                maxSpeed = currSpeed - 1
            
        return perfectSpeed