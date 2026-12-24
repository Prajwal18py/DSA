class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        low , high = 0 , n-1
        while low <= high:
            guess = (low + high)//2
            if nums[guess] == target:
                return guess
            elif nums[guess] < target:
                low = guess + 1
            else:
                high = guess - 1
        return -1