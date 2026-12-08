class Solution:
    def triangleType(self, nums: List[int]) -> str:
        a,b,c=nums
        if a+c<=b or a+b<=c or b+c<=a :
            return "none"
        if a==b==c:
            return "equilateral"
        if a==b or b==c or a==c:
            return "isosceles"
        return "scalene" 