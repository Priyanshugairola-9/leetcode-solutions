class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count=Counter(arr)
        for i in arr:
            if count[i]==1:
                k=k-1
                if k==0:
                    return i
        return ""