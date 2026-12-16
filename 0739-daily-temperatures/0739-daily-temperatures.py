class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        res = [0] * n
        st = []

        res[n-1] = 0
        st.append(n-1)
        
        for i in range(n-2,-1,-1):
            while st and temperatures[st[-1]] <= temperatures[i]:
                st.pop()
            if not st:
                res[i] = 0
            else:
                res[i] = st[-1] - i
            
            st.append(i)
        return res