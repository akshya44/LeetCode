
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_a] = root_b

        # Connect swappable indices
        for a, b in pairs:
            union(a, b)

        # Group characters by connected component
        groups = defaultdict(list)

        for i, char in enumerate(s):
            groups[find(i)].append(char)

        # Sort characters in descending order
        for chars in groups.values():
            chars.sort(reverse=True)

        # Build the smallest possible string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)
