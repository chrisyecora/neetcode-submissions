class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        while l < r:
            while not s[l].isalnum() and l < r:
                print(f'skipping <{l}>')
                l += 1
            while not s[r].isalnum() and r > l:
                print(f'skipping <{r}>')
                r -= 1
            
            print(f's[l] is {s[l]}')
            print(f's[r] is {s[r]}')

            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
    
        return True