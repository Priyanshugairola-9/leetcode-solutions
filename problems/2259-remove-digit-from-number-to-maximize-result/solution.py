class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        res=""
        for i in range(len(number)):
            if number[i]==digit:
                new_num=number[:i]+number[i+1:]
                res=max(new_num,res)
        return res