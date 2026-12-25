class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        # finding first occurence
        low , high = 0 , n-1
        first = -1
        while low <= high:
            guess = (low + high)//2
            if nums[guess] < target:
                low = guess + 1
            elif nums[guess] > target:
                high = guess - 1
            else:
                first = guess
                high = guess - 1
        
        # finding last occurence
        low , high = 0 , n-1
        last = -1
        while low <= high:
            guess = (low + high)//2
            if nums[guess] < target:
                low = guess + 1
            elif nums[guess] > target:
                high = guess - 1
            else:
                last = guess
                low = guess + 1
        
        return [first,last]
            
        