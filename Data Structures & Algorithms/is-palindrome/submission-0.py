class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned= "".join(char.lower() for char in s if char.isalnum())
        n = len(cleaned)
        if cleaned == "" or n==1:
            return True
        left, right = 0 , n-1 

        while left<=right:
            if cleaned[left]==cleaned[right]:
                left+=1
                right-=1
                continue
            return False
        return True