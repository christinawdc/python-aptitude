class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        m1=list(magazine)
        for i in ransomNote:
            if i not in m1:
                return False
            else:
                m1.remove(i)
        return True
        
