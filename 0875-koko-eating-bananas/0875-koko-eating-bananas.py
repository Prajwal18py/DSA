class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        def hours_needed(speed):
            hours = 0
            for bananas in piles:
                hours += bananas // speed
                if bananas % speed != 0:
                    hours += 1
            return hours
        
        low , high = 1,max(piles)
        res = -1

        while low <= high:
            guess = (low+high) // 2
            if hours_needed(guess) > h: #slow
                low = guess + 1
            else:
                res = guess
                high = guess - 1
        
        return res 
        