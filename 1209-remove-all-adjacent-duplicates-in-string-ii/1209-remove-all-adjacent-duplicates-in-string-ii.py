class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        n = len(s)
        st = []
        for i in range(n):
            c = s[i]
            if not st:
                st.append([c,1])
                continue
            if st[-1][0] != c:
                st.append([c,1])
                continue
            if st[-1][1] < k-1:
                p = st.pop()
                st.append([p[0],p[1]+1])
                continue
            st.pop()
            
        res = ""
        while st:
            p = st.pop()
            while p[1] > 0:
                res += p[0]
                p[1] -= 1
        return res[::-1]
        