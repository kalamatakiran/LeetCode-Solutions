class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        richest=0
        for i in accounts:
            s=0
            for j in i:
                s+=j
            if s>richest:
                richest=s
        return richest