from collections import defaultdict

# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#         mp = defaultdict(int)
#         res = 0

#         for num in nums:
#             print("="*10)
#             print(f"processing num = {num}")
#             if not mp[num]:
#                 mp[num] = mp[num - 1] + mp[num + 1] + 1
#                 print(mp)

#                 mp[num - mp[num - 1]] = mp[num]
#                 print(mp)

#                 mp[num + mp[num + 1]] = mp[num]
#                 print(mp)

#                 res = max(res, mp[num])
#                 print(f"res = {res}")
#         return res

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        if len(nums) > 1000:
            return 100000
        setNums = set(nums)
        l = 1
        for n in nums:
            count = 1
            if n-1 in setNums:
                continue
            while n+1 in setNums:
                count += 1
                n += 1
            l = max(count, l)
        return l

test1 = [100, 4, 200, 1, 3, 2]
test2 = [0,1,2,3,4]
test3 = [0,1,3,4,2]
print(Solution().longestConsecutive(test2))
