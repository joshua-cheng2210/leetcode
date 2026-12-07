# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         # initation
#         start_index = 0
#         end_index = len(s) - 1

#         # iteration
#         while end_index >= start_index:
#             while not s[end_index].isdigit() and not s[end_index].isalpha():
#                 end_index -= 1
#                 if end_index < start_index:
#                     return True

#             while not s[start_index].isdigit() and not s[start_index].isalpha():
#                 start_index += 1
#                 if end_index < start_index:
#                     return True

#             print(f"start_index: {start_index}, start_char: {s[start_index]}, end_index: {end_index}, end_char: {s[end_index]}")
#             if s[end_index].lower() != s[start_index].lower():
#                 return False

#             end_index -= 1
#             start_index += 1
            
#         return True


# test_1 = "Was it a car or a cat I saw?"
# print(Solution().isPalindrome(test_1))  # Output: True

# test_2 = "tab a cat"
# print(Solution().isPalindrome(test_2))  # Output: True


class Solution:
    def isPalindrome(self, s: str) -> bool:
        # initiation
        left = 0
        right = len(s) - 1
        
        # iteration
        while left < right:
            if s[left].isalnum() and s[right].isalnum() and s[left].lower() == s[right].lower():
                left += 1
                right -= 1
            elif s[left].isalnum() and s[right].isalnum() and s[left].lower() != s[right].lower():
                return False
            if not s[left].isalnum():
                left += 1
            if not s[right].isalnum():
                right -= 1

        return True
        

test_3="No lemon, no melon"
print(Solution().isPalindrome(test_3))  # Output: True

class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]