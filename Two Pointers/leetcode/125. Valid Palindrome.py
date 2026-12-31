class Solution:
    def isPalindrome(self, s: str) -> bool:
        v = "".join(char for char in s if char.isalnum())
        # if v is null:
        #     retunr True
        n = len(v)
        left = 0
        right =n-1
        while left < right:
            if v[left].lower() != v[right].lower():
                return False
            left =  left + 1
            right = right - 1
        return True