class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        index_map = {name: i for i, name in enumerate(list1)}
        min_sum = float("inf")
        result: list[str] = []

        for j, name in enumerate(list2):
            if name in index_map:
                curr_sum = index_map[name] + j
                if curr_sum < min_sum:
                    min_sum = curr_sum
                    result = [name]
                elif curr_sum == min_sum:
                    result.append(name)

        return result