class Solution:
    def countKeyChanges(self, s: str) -> int:
        low=s.lower()
        cnt=0
        for i in range(len(low)-1):
            if low[i]!=low[i+1]:
                cnt+=1
        return cnt