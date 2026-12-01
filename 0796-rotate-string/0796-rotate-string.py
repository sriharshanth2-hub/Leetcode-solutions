class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        x = s+s
        if goal in x and len(s) == len(goal) :
            return True
        else :
            return False