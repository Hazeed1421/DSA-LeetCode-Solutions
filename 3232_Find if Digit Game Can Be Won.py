class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        one=0
        two=0
        for i in nums:
            if len(str(i))==1:
                one+=i
            else:
                two+=i
        if one>two or two>one:
            return True
        else:
            return False
        