class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        n = len(arr)
        res = -1
        low , high = 0 , n-1
        while low <= high:
            guess = (low+high)//2
            if arr[guess] < arr[guess+1]:
                low = guess + 1
            else:
                res = guess
                high = guess - 1
        return res