class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        stack = []
        if len(s)!=len(t):
            return False
        for i in s:
            stack.append(i)
        for i in t:
            if i in stack:
                stack.remove(i)
            else:
                stack.append(i)
        if not stack:
            return True
        return False
