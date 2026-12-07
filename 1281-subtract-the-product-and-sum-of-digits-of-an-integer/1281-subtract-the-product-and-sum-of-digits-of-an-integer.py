class Solution:
    def subtractProductAndSum(self, num: int) -> int:
        sum=0
        mul=1
        while num>0:
            digit=num%10
            sum=sum+digit
            mul=mul*digit
            num//=10
        return mul-sum