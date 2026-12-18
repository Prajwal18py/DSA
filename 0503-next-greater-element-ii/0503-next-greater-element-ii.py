class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0] * n
        st = []

        for i in range(n-2,-1,-1):
            st.append(nums[i])

        for i in range(n-1,-1,-1):
            while st and st[-1] <= nums[i]:
                st.pop()

            if not st:
                res[i] = -1
            else:
                res[i] = st[-1]
            
            st.append(nums[i])

        return res 