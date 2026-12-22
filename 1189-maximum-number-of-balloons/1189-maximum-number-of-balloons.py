class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        have = {}
        for ch in text:
            have[ch] = have.get(ch,0) + 1
        
        need = {"b":1,"a":1,"l":2,"o":2,"n":1}
        
        res = float("inf")
        
        for c,f_need in need.items():
            f_have = have.get(c,0)
            times = f_have // f_need
            res = min(res,times)
        return res

        