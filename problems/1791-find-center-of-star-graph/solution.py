class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        i=len(edges[0])-1
        while i>=0:
            if edges[0][i] in edges[1]:
                return edges[0][i]
            else:
                i=i-1