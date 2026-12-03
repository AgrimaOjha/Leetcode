from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Assign unique group IDs to ungrouped items (-1) so each stays independent
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: dict[int, list[int]] = defaultdict(list)
        item_indegree = [0] * n

        group_graph: dict[int, list[int]] = defaultdict(list)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                # Item dependency: prev must come before curr
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency: if groups differ, prev's group must precede curr's group
                prev_grp = group[prev]
                if prev_grp != curr_grp:
                    group_graph[prev_grp].append(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(
            num_nodes: int, adj: dict[int, list[int]], indegree: list[int]
        ) -> list[int]:
            q = deque([u for u in range(num_nodes) if indegree[u] == 0])
            order: list[int] = []

            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return order if len(order) == num_nodes else []

        sorted_items = topo_sort(n, item_graph, item_indegree)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(total_groups, group_graph, group_indegree)
        if not sorted_groups:
            return []

        # Bucket sorted items by their group
        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for grp in sorted_groups:
            result.extend(grouped_items[grp])

        return result