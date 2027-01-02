class Solution:
    def secondHighest(self, s: str) -> int:
        l=set()
        for i in s:
            if i.isdigit()==True:
                l.add(int(i))
            else:
                continue
        l=sorted(l)
        if len(l)<2:
            return -1
        else:
            return l[-2]