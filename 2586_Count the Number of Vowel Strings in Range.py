class Solution:
    def vowelStrings(self, words: list[str], left: int, right: int) -> int:
        cnt=0
        for i in range(left,right+1):
            j=words[i]
            if j[0] in 'aeiou' and j[-1] in 'aeiou':
                cnt+=1
        return cnt
        