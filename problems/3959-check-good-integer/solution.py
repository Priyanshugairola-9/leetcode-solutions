class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digit_sum=0
        squared_sum=0
        while n>0:
            num=n%10
            digit_sum=digit_sum+num
            squared_sum=squared_sum+num*num
            n=n//10
        return squared_sum-digit_sum>=50