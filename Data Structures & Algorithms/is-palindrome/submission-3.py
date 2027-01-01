class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1
        s = s.lower()
        print(f"{left=}{right=}{s=}")
        s = s.lower()
        while left<right:
            leftc = s[left]
            rightc = s[right]
            while not ('a' <= leftc <= 'z') and left<right and not ('0' <= leftc <= '9'):
                left+=1
                leftc = s[left]
            while not ('a' <= rightc <= 'z') and left<right and not ('0' <= rightc <= '9'):
                right-=1
                rightc = s[right]

            if leftc != rightc:
                return False

            left+=1
            right-=1
        return True