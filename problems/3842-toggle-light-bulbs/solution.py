class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res=set()
        for b in bulbs:
            if b in res:
                res.remove(b)
            else:
                res.add(b)
        return sorted(res)