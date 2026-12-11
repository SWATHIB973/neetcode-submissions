class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        cleaned=''.join(char.lower() for char in s if  char.isalnum())

        reverse_str= cleaned[::-1]

        return cleaned==reverse_str

        