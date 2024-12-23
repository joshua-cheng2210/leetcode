# # from collections import Counter
# # class Solution(object): # you understood the question wrongly
# #     def minWindow(self, s, t): # s = "ADOBECODEBANC", t = "ABC" --> "BANC"
# #         """
# #         :type s: str
# #         :type t: str
# #         :rtype: str
# #         """
# #         # idea1:for index m in s, run by index n in t until its empty. if it doesn't become empty, restart on the next index
# #         # initialization
# #         front_index = 0
# #         back_index = 0
# #         t_len = len(t) # 3
# #         t = Counter(t) # {'A' = 1, 'B' = 1, 'C' = 1}
# #         out = ""
# #         temp_t = Counter() # {}

# #         while back_index < len(s): # 8 + 3 <= 13
# #             if s[back_index] in t: # s = "0A1D2O3B4E5C6O7D8E9B10A11N12C"
# #                 temp_t[s[back_index]] += 1 # {'A' = 1, 'B' = 2, "c" = 1}
# #                 while temp_t[s[back_index]] > t[s[back_index]] and front_index <= back_index: # if temp_t has any val bigger than t --> - move the front_index forward - remove that vale from temp_t if it exist
# #                     # do something
# #                     if s[front_index] in temp_t:
# #                         temp_t[s[front_index]] -= 1 # {'A' = 0, 'B' = 1, "c" = 1}
# #                     front_index += 1 # 2
# #                 while s[front_index] not in t and front_index < back_index:
# #                     front_index += 1
# #                 if temp_t == t and (out == "" or (out != "" and back_index - front_index + 1 < len(out))): # if the t is within the front and back index --> assign new out if its shorter
# #                     out = s[front_index: back_index + 1] # [0: 6] 
# #             back_index += 1 # 6
# #         return out

# # note:
# # - 1) reiterate what you understand about the question 2) ask as many clarifying questions as possible 3) think of as many test cases example as possible and try to think about edge cases

# # from collections import Counter
# # class Solution(object): # you understood the question wrongly
# #     def minWindow(self, s, t): # s = "ADOBECODEBANC", t = "ABC" --> "BANC"
# #         """
# #         :type s: str
# #         :type t: str
# #         :rtype: str
# #         """
# #         # idea1:for index m in s, run by index n in t until its empty. if it doesn't become empty, restart on the next index
# #         # initialization
# #         front_index = 0
# #         back_index = 0
# #         t_len = len(t) # 3
# #         t = Counter(t) # {'A' = 1, 'B' = 1, 'C' = 1}
# #         out = ""
# #         temp_t = Counter() # {}

# #         while back_index < len(s): # 8 + 3 <= 13
# #             if s[back_index] in t: # s = "0A1D2O3B4E5C6O7D8E9B10A11N12C"
# #                 temp_t[s[back_index]] += 1 # {'A' = 1, 'B' = 2, "c" = 1}
# #                 while temp_t[s[back_index]] > t[s[back_index]] and front_index <= back_index: # if temp_t has any val bigger than t --> - move the front_index forward - remove that vale from temp_t if it exist
# #                     # do something
# #                     if s[front_index] in temp_t: 
# #                         temp_t[s[front_index]] -= 1 # {'A' = 0, 'B' = 1, "c" = 1}
# #                     front_index += 1 # 2
# #                 while s[front_index] not in t and front_index < back_index:
# #                     front_index += 1
# #                 if temp_t == t and (out == "" or (out != "" and back_index - front_index + 1 < len(out))): # should be temp_t > t - todo
# #                     out = s[front_index: back_index + 1] # [0: 6] 
# #             back_index += 1 # 6
# #         return out

# from collections import Counter # some wierd syntax comparison with Counter() that is not the same on the leetcode debugger
# class Solution(object): 
#     def minWindow(self, s, t): # s = "0aaaaaaaaaaaa12bbbbb17c18dd", t = "acbdd" --> "abbbbbcdd"
#         """
#         :type s: str
#         :type t: str
#         :rtype: str
#         """
#         # initialization
#         front_index = 0
#         back_index = 0
#         t = Counter(t) # {'a':1,'b':1,'c':a,'d':2}
#         out = ""
#         temp_t = Counter() 
#         for x in t: # {'a':0,'b':0,'c':a,'d':0}
#             temp_t[x] = 0

#         # iteration
#         while back_index < len(s): # 0 <= 19
#             while s[front_index] not in t and front_index < back_index:
#                 front_index += 1
#             if s[back_index] in t: 
#                 temp_t[s[back_index]] += 1 
#                 while (s[front_index] not in t) or (temp_t >= t and front_index < back_index):
#                     if (s[front_index] not in t):
#                         front_index += 1
#                     elif temp_t[s[front_index]] - 1 >= t[s[front_index]]:
#                         temp_t[s[front_index]] -= 1
#                         front_index += 1
#                     else:
#                         break
#                 if temp_t >= t and (out == "" or (out != "" and back_index - front_index + 1 < len(out))): # should be temp_t > t - todo
#                     out = s[front_index: back_index + 1] 
#             back_index += 1 
#         return out

# from collections import Counter

# c1 = Counter({'a': 1, 'c': 1, 'b': 1, 'd': 2})
# # c2 = Counter({'a': 2, 'c': 0, 'b': 0, 'd': 0})
# c2 = Counter({'a': 0, 'c':0})
# print(c1, c2, c1 >= c2)

# from collections import Counter

# class Solution(object): 
#     def minWindow(self, s, t):
#         """
#         :type s: str
#         :type t: str
#         :rtype: str
#         """
#         # Initialization
#         front_index = 0
#         back_index = 0
#         t_counter = Counter(t)
#         temp_t = Counter()
#         min_len = float('inf')
#         start = 0
        
#         # Iteration
#         while back_index < len(s):
#             if s[back_index] in t_counter:
#                 temp_t[s[back_index]] += 1
                
#             # Check if current window contains all characters with required counts
#             while all(temp_t[char] >= t_counter[char] for char in t_counter):
#                 current_len = back_index - front_index + 1
#                 if current_len < min_len:
#                     min_len = current_len
#                     start = front_index
                    
#                 if s[front_index] in temp_t:
#                     temp_t[s[front_index]] -= 1
#                 front_index += 1

#             back_index += 1
        
#         return s[start:start+min_len] if min_len != float('inf') else ""

from collections import defaultdict

class Solution(object):
  def minWindow(self, s, t):
    """
    :type s: str
    :type t: str
    :rtype: str
    """
    # evaluation:
    # - time complexity: O(m + n)
    # - space complexity: O(1) # cosntant because the default dict is not build on the array of t but on the set of t
    m = len(s)
    n = len(t)
    if n > m:
      return ""
    if t in s:
      return t
    
    count = defaultdict(int)
    for c in t:
      count[c] += 1
    
    target = len(t)
    win = (0, len(s) + 1)
    i = 0

    for j in range(len(s)):
      if count[s[j]] > 0:
        target -= 1
      count[s[j]] -= 1
      if target == 0:
        while count[s[i]] != 0:
          count[s[i]] += 1
          i += 1
        if j - i < win[1] - win[0]:
          win = (i, j)
        count[s[i]] += 1
        target += 1
        i += 1
    return "" if win[1] > len(s) else s[win[0]:win[1]+1]