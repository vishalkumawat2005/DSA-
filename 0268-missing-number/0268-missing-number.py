class Solution:
    def missingNumber(self, nums: list[int]) -> int:
       n=len(nums)
       actual_nums=n*(n+1)//2
       nums_sum=sum(nums)
       return actual_nums-nums_sum