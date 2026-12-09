class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi=float('-inf')
        curr=0
        for i in nums:
            curr+=i
            maxi=max(curr,maxi)
            if curr<0:
                curr=0
        return maxi

        