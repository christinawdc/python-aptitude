class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n!=1:
            sum=0
            if n in seen:
                return False
            seen.add(n)
            while (n>0):
                sum+=(n%10)**2
                n=n//10
            n=sum
        return True
