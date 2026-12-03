
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_items = [[] for _ in range(m)]

        for i in range(n):
            group_items[group[i]].append(i)

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        # Build both graphs
        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    item_graph[j].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sorting function
        def topo_sort(graph, indegree, nodes):
            queue = deque(
                node for node in nodes if indegree[node] == 0
            )

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == len(nodes) else []

        # Sort groups
        group_order = topo_sort(
            group_graph, group_indegree, range(m)
        )

        if len(group_order) != m:
            return []

        answer = []

        # Sort items inside each group
        for g in group_order:
            items = group_items[g]

            item_order = topo_sort(
                item_graph, item_indegree, items
            )

            if len(item_order) != len(items):
                return []

            answer.extend(item_order)

        return answer
