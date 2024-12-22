# class Solution(object):
#     def canCompleteCircuit(self, gas, cost): # gas = [1,2,3,4,5], cost = [3,4,5,1,2]
#         """
#         :type gas: List[int]
#         :type cost: List[int]
#         :rtype: int
#         """
#         # idea0: brute force --> time: O(n^2)
#         # idea1: take gas - cost 
#         # initialization
#         # gas - cost --> [-2, -2, -2, 3, 3] (for every index, the index will tell the remaining amount of gas after travelling to the next index)
#         # index = 3, gas remaining = 0 (you can only move forward if your gas remaining >= 0)
#         # index = 4, gas remaining = 0 + 3 = 3
#         # index = 0, gas remaining = 3 + 3 = 6
#         # index = 1, gas remaining = 6 - 2 = 4
#         # index = 2, gas remaining = 6 - 2 = 4 - 2 = 2
#         # index = 3, gas remaining = 6 - 2 = 4 - 2 = 2 - 2 = 0 (reached back at index 3)

#         # iteration: dilemma: with the derived array, how do we process this information in 1 iteration?
#         # - question: whem im at index 3, what do i want to know? the sum of the previous indexes? -6
#         # idex = 0; mem = [o:-2, 1: -2]

#         # idea2: instead of making this derived array, what if i create a cumulative array?
#         # initialization:
#         # gas - cost --> [-2, -2, -2, 3, 3] --> [-2, -4, -6, -3, 0] --> if any element >= 0, theres a solution --> (for every index, it tells the total cost to travel to the next index from index 0)

#         # iteration: how do i process this cumu derived array? iterate from the back
#         # index = 4: total_cost to move to the end of the array: 3 ; cost to move to that index (idx 4 - 1 = 3) = -3 --> 3 + -3 >= 0
#         # index = 3: total_cost to move to the end of the array: 3 + 3 = 6 ; cost to move to that index (idx 3 - 1 = 2) = -6 --> 6 + -6 >= 0
#         # index = 2: total_cost to move to the end of the array: 6 + -6 = 0 ; cost to move to that index (idx 2 - 1 = 1) = -4 --> -6 + -4 !>= -10 (ans = index 3)

#         # initialization:
#         cumulative_cost = 0
#         cost_index = 0
#         index = 0
#         out = -1
#         while index < len(cost):
#             cost_index = gas[index] - cost[index]
#             cumulative_cost += cost_index

#             cost[index] = cumulative_cost # stores the total cost travelling to the next index from index 0
#             gas[index] = cost_index # stores the remaining gas after travelling to the next index

#             index += 1

#         # iteration: # gas: [-2, -2, -2, 3, 3] --> cost: [-2, -4, -6, -3, 0] # flawed logic: it will always ends up to calculating the sum of the gast array
#         cost_to_finish = 0
#         index = len(cost) - 1
#         while index >= 0: # might be > 1 # 4
#             cost_to_finish += gas[index] # 3
#             cost_to_index = cost[index - 1] # -3
#             if cost_to_index + cost_to_finish < 0:
#                 return (index + 1) % len(cost)
#             index -= 1
#         return out

# class Solution(object):
#     def canCompleteCircuit(self, gas, cost): # gas = [1,2,3,4,5], cost = [3,4,5,1,2]
#         """
#         :type gas: List[int]
#         :type cost: List[int]
#         :rtype: int
#         """
#         # idea0: brute force --> time: O(n^2)
#         # idea1: take gas - cost 
#         # initialization
#         # gas - cost --> [-2, -2, -2, 3, 3] (for every index, the index will tell the remaining amount of gas after travelling to the next index)
#         # index = 3, gas remaining = 0 (you can only move forward if your gas remaining >= 0)
#         # index = 4, gas remaining = 0 + 3 = 3
#         # index = 0, gas remaining = 3 + 3 = 6
#         # index = 1, gas remaining = 6 - 2 = 4
#         # index = 2, gas remaining = 6 - 2 = 4 - 2 = 2
#         # index = 3, gas remaining = 6 - 2 = 4 - 2 = 2 - 2 = 0 (reached back at index 3)

#         # iteration: dilemma: with the derived array, how do we process this information in 1 iteration?
#         # - question: whem im at index 3, what do i want to know? the sum of the previous indexes? -6
#         # idex = 0; mem = [o:-2, 1: -2]

#         # idea2: instead of making this derived array, what if i create a cumulative array?
#         # initialization:
#         # gas - cost --> [-2, -2, -2, 3, 3] --> [-2, -4, -6, -3, 0] --> if any element >= 0, theres a solution --> (for every index, it tells the total cost to travel to the next index from index 0)

#         # iteration: how do i process this cumu derived array? iterate from the back
#         # index = 4: total_cost to move to the end of the array: 3 ; cost to move to that index (idx 4 - 1 = 3) = -3 --> 3 + -3 >= 0
#         # index = 3: total_cost to move to the end of the array: 3 + 3 = 6 ; cost to move to that index (idx 3 - 1 = 2) = -6 --> 6 + -6 >= 0
#         # index = 2: total_cost to move to the end of the array: 6 + -6 = 0 ; cost to move to that index (idx 2 - 1 = 1) = -4 --> -6 + -4 !>= -10 (ans = index 3)

#         # initialization:
#         cumulative_cost = 0
#         cost_index = 0
#         index = 0
#         out = -1
#         while index < len(cost):
#             cost_index = gas[index] - cost[index]
#             cumulative_cost += cost_index

#             cost[index] = cumulative_cost # stores the total cost travelling to the next index from index 0
#             gas[index] = cost_index # stores the remaining gas after travelling to the next index

#             index += 1

#         if cost[-1] < 0:
#             return -1

#         # iteration: # gas: [-2, -2, -2, 3, 3] --> cost: [-2, -4, -6, -3, 0] # flawed logic: it will always ends up to calculating the sum of the gast array
#         cost_to_finish = 0
#         index = len(cost) - 1
#         while index >= 0: # might be > 1 # 4
#             if gas[index] < 0:
#                 cost_to_finish += gas[index] # 3
#                 index -= 1
#                 continue
#             cost_to_finish += gas[index] # 3
#             cost_to_index = cost[index] # -3
#             if cost_to_index + cost_to_finish >= 0:
#                 out = index
#             index -= 1
#         return out
            


# class Solution(object):
#     def canCompleteCircuit(self, gas, cost): # gas = [1,2,3,4,5], cost = [3,4,5,1,2]
#         """
#         :type gas: List[int]
#         :type cost: List[int]
#         :rtype: int
#         """      
#         # evaluation:
#         # - time complexity: O(n)
#         # - space complexity: O(n)
#         # initialization:
#         front_cumulative_cost = 0
#         front_cumulative = []
#         back_cumulative = [0] * len(cost)
#         cost_index = 0
#         index = 0
#         out = -1
#         while index < len(cost):
#             cost_index = gas[index] - cost[index]
#             front_cumulative_cost += cost_index

#             front_cumulative.append(front_cumulative_cost) # stores the total cost travelling to the next index from index 0
#             gas[index] = cost_index # stores the remaining gas after travelling to the next index

#             index += 1

#         if cost[-1] < 0:
#             return -1
        
#         index = len(gas) - 1
#         back_cumulative_cost = 0
#         for i in range(len(gas) - 1, -1, -1):
#             back_cumulative_cost += gas[i]
#             back_cumulative[i] = back_cumulative_cost

#         # iteration: # gas: [-2, -2, -2, 3, 3] --> front cumu: [-2, -4, -6, -3, 0]; back_cumu: [0,-2,-4,6,3]
#         # idea3: conditions for the answer
#         # - can you pass through every index ahead till the end without going < 0
#         # - can you pass through every index ahead with more than the front cumulative sum > 0
        
#         # itaration:
#         worst_index = front_cumulative.index(min(front_cumulative))
#         index = worst_index + 1
#         if front_cumulative[worst_index] >= 0:
#             index = 0
#             return 0
#         while index < len(cost):
#             if back_cumulative[index] >= (-1*front_cumulative[worst_index]) and (back_cumulative[index] + front_cumulative[index - 1] >= 0):
#                 return index
#             index += 1
    
#         return -1

class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        sum_gas=sum(gas)
        sum_cost=sum(cost)
        if sum_cost>sum_gas:
            return -1
        current=0
        index=0
        for i in range(len(gas)):
            current+=gas[i]-cost[i]
            if current<0:
                current=0
                index=i+1
        return index

# note:
# - need to get better at identifying the patterns of the answer
# - maybe draw a graph next time would help?
# - sequence of questions: 1) how to verify if there is a valid answer 2) what is the pattern of the answer 3) what you imagine should happen when you iterate through the list

