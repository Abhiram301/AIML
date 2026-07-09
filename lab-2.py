"""Demonstrates BFS and DFS traversals on a simple social network graph.

Minor non-functional refactor: type hints and a builder for the sample graph.
"""

from collections import deque
from typing import Dict, List, Optional


def bfs(graph: Dict[str, List[str]], start: str, goal: str) -> Optional[List[str]]:
    print(f"\n--- BFS Traversal ({start} -> {goal}) ---")
    queue = deque([[start]])
    visited = []

    step = 1
    while queue:
        queue_state = [path[-1] for path in queue]
        qs = ", ".join(queue_state) or "empty"
        vs = ", ".join(visited) or "none"
        print(f"Step {step:02d} — Queue: {qs} | Visited: {vs}")

        path = queue.popleft()
        node = path[-1]

        if node == goal:
            print(f"Goal '{goal}' reached!")
            print(f"  Final Path Found by BFS: {' -> '.join(path)}")
            return path

        if node not in visited:
            visited.append(node)

            for neighbor in sorted(graph.get(node, [])):
                if neighbor not in visited:
                    queue.append(path + [neighbor])

        step += 1


def dfs(graph: Dict[str, List[str]], start: str, goal: str) -> Optional[List[str]]:
    print(f"\n--- DFS Traversal ({start} -> {goal}) ---")
    stack = [[start]]
    visited = []

    step = 1
    while stack:
        stack_state = [path[-1] for path in stack]
        ss = ", ".join(stack_state) or "empty"
        vs = ", ".join(visited) or "none"
        print(f"Step {step:02d} — Stack: {ss} | Visited: {vs}")

        path = stack.pop()
        node = path[-1]

        if node == goal:
            print(f"Goal '{goal}' reached!")
            print(f"  Final Path Found by DFS: {' -> '.join(path)}")
            return path

        if node not in visited:
            visited.append(node)

            # Reverse order so alphabetical order is followed
            for neighbor in sorted(graph.get(node, []), reverse=True):
                if neighbor not in visited:
                    stack.append(path + [neighbor])

        step += 1


def build_social_network() -> Dict[str, List[str]]:
    return {
        'Alice': ['Charlie', 'David'],
        'Bob': ['Emma', 'Fred'],
        'Charlie': ['Alice', 'Emma'],
        'David': ['Alice', 'Emma', 'Fred'],
        'Emma': ['Bob', 'Charlie', 'David'],
        'Fred': ['Bob', 'David']
    }


if __name__ == "__main__":
    social_network = build_social_network()

    bfs(social_network, 'Alice', 'Bob')
    dfs(social_network, 'Alice', 'Bob')