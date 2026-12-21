class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        need = {}
        have = {}

        for ch in ransomNote:
            need[ch] = need.get(ch,0) + 1
        
        for ch in magazine:
            have[ch] = have.get(ch,0) + 1
        
        return self.func(have,need)
    
    def func(self,have,need):
        for c , f_need in need.items():
            f_have = have.get(c,0)
            if f_have < f_need:
                return False
        return True
        