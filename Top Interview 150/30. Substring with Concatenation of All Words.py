# class Solution(object):
#     def findSubstring(self, s, words):
#         """
#         :type s: str
#         :type words: List[str]
#         :rtype: List[int]
#         """
#         # questions and assumptions:
#         # - will there be in any case where
#             # - words have duplicated elements? - yes
#             # - words is an array like this --> ["abc", "bcd", "cde", "def"]
#         # - will the string s be like "qwertyuiop" and words be like ["qwe", "tyu"]
        
#         # idea 1: 
#         # initialization
#         # get the length of each word, x --> read x amount each time
#         word_len = len(words[0])
#         num_words = len(words)
#         temp_words = words[:]
#         out = []
#         front_index = 0
#         back_index = 0

#         # iteration
#         # if the permutation breaks, index += 1, restart the words list (words = temp_words)
#         # if you just found a permutation: question: should i 1) index += 1and start the prcess again? making it O(n^2) 2) or what other strat can i implement? i think just front_index and back_index should suffice --> if found perm: front_index + x && - the word you iterate over from the list
#         while (back_index + word_len) <= len(s) and (back_index + (word_len * num_words)) <= len(s):
#             while (back_index + word_len) <= len(s) and s[back_index: back_index + word_len] in words and words != []:
#                 words.remove(s[back_index: back_index + word_len])
#                 back_index += word_len
#             if words == []:
#                 out.append(front_index)
#                 front_index += 1
#                 back_index = front_index
#                 words = temp_words[:]
#             else:
#                 words = temp_words[:]
#                 front_index += 1
#                 back_index = front_index
#         return out


# from collections import Counter

# class Solution(object):
#     def findSubstring(self, s, words):
#         """
#         :type s: str
#         :type words: List[str]
#         :rtype: List[int]
#         """
#         # evaluation:
#         # - time complexity: O(n + m)
#         # - space complexity: O(n + m)
#         if not s or not words:
#             return []
        
#         word_len = len(words[0])
#         num_words = len(words)
#         total_len = word_len * num_words
#         word_count = Counter(words)
#         result = []
        
#         # Sliding window approach for each possible starting point
#         for i in range(word_len):
#             left = i
#             right = i
#             temp_count = Counter()
            
#             while right + word_len <= len(s):
#                 word = s[right:right + word_len]
#                 right += word_len
                
#                 if word in word_count:
#                     temp_count[word] += 1
                    
#                     # If word count exceeds the allowed count, shrink the window
#                     while temp_count[word] > word_count[word]:
#                         temp_count[s[left:left + word_len]] -= 1
#                         left += word_len
                    
#                     # If the window matches, record the starting index
#                     if right - left == total_len:
#                         result.append(left)
#                 else:
#                     # Reset the window if word not in `words`
#                     temp_count.clear()
#                     left = right
        
#         return result

# note:
# - you are given 2 arrays, it is at least O(n) iff you don't have to compare both arrays with each other
# - take note of this O(n^2) sliding window question and how it iterate. (this is the first O(n^2) sliding winddow - q30)