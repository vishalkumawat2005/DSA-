class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        count=0
        count_not=0
        for i in range(1,n+1):
            if i%m==0:
                count+=i
            else:
                count_not+=i
        return count_not-count