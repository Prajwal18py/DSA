class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        res = -1
        low , high = 0 , n-1
        while low <= high:
            guess = (low + high) // 2
            if nums[guess] > nums[n-1]:
                low = guess + 1
            else:
                res = guess
                high = guess - 1
        return nums[res]