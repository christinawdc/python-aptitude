class Solution:
    def canAliceWin(self, n: int) -> bool:
        player,rem,i=0,n,10
        if rem < i : 
            return False
        while rem>=i:
            rem=rem-i
            i-=1
            player+=1
        if player%2==0:
            return False
        return True
