class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        hash={}
        words=s.split()
        if len(pattern)!=len(words):
            return False
        for i in range(len(pattern)):
            if pattern[i] not in hash:
                if words[i] in hash.values():
                    return False
                hash[pattern[i]]=words[i]
            elif hash[pattern[i]]!=words[i]:
                return False
        return True 
