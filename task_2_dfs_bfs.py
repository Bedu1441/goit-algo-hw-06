"""Алгоритми обходу графа (DFS і BFS) для мережі музеїв Києва."""

from collections import deque
from typing import Dict, List, Optional
import networkx as nx

from graph_builder import create_kyiv_museums_graph


def depth_first_search(graph: nx.Graph, start_node: str) -> List[str]:
    """
    Виконує пошук у глибину (DFS) від початкової вершини.

    Args:
        graph: Граф музеїв.
        start_node: Стартовий музей.

    Returns:
        Список музеїв у порядку їх відвідування.
    """
    visited: set[str] = set()
    visit_order: List[str] = []

    def _dfs(node: str) -> None:
        visited.add(node)
        visit_order.append(node)

        # Сусідів сортуємо для стабільності результатів
        for neighbor in sorted(graph.neighbors(node)):
            if neighbor not in visited:
                _dfs(neighbor)

    _dfs(start_node)
    return visit_order


def breadth_first_search(graph: nx.Graph, start_node: str) -> List[str]:
    """
    Виконує пошук у ширину (BFS) від початкової вершини.

    Args:
        graph: Граф музеїв.
        start_node: Стартовий музей.

    Returns:
        Список музеїв у порядку відвідування.
    """
    visited: set[str] = {start_node}
    visit_order: List[str] = []

    queue: deque[str] = deque([start_node])

    while queue:
        current = queue.popleft()
        visit_order.append(current)

        for neighbor in sorted(graph.neighbors(current)):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visit_order


def depth_first_path(
    graph: nx.Graph, start_node: str, target_node: str
) -> Optional[List[str]]:
    """
    Пошук одного шляху між двома музеями за допомогою DFS.

    Args:
        graph: Граф музеїв.
        start_node: Початковий музей.
        target_node: Цільовий музей.

    Returns:
        Список музеїв — шлях, або None якщо шляху немає.
    """
    visited: set[str] = set()
    path: List[str] = []

    def _dfs(node: str) -> bool:
        visited.add(node)
        path.append(node)

        if node == target_node:
            return True

        for neighbor in sorted(graph.neighbors(node)):
            if neighbor not in visited:
                if _dfs(neighbor):
                    return True

        path.pop()
        return False

    found = _dfs(start_node)
    return path if found else None


def breadth_first_path(
    graph: nx.Graph, start_node: str, target_node: str
) -> Optional[List[str]]:
    """
    Пошук найкоротшого шляху за кількістю ребер між музеями за допомогою BFS.

    Args:
        graph: Граф музеїв.
        start_node: Стартовий музей.
        target_node: Цільовий музей.

    Returns:
        Список музеїв — шлях у мінімальну кількість кроків.
    """
    visited: set[str] = {start_node}
    parents: Dict[str, Optional[str]] = {start_node: None}
    queue: deque[str] = deque([start_node])

    while queue:
        current = queue.popleft()

        if current == target_node:
            break

        for neighbor in sorted(graph.neighbors(current)):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = current
                queue.append(neighbor)

    if target_node not in parents:
        return None

    # Відновлення шляху із кінцевої точки
    path: List[str] = []
    current: Optional[str] = target_node
    while current is not None:
        path.append(current)
        current = parents[current]

    return list(reversed(path))


if __name__ == "__main__":
    graph = create_kyiv_museums_graph()

    start = "Art Museum"
    target = "WW2 Museum"

    print("=== Обхід DFS і BFS ===")
    print("DFS:", depth_first_search(graph, start))
    print("BFS:", breadth_first_search(graph, start))

    print("\n=== Порівняння шляхів DFS та BFS ===")
    print("DFS шлях:", depth_first_path(graph, start, target))
    print("BFS шлях:", breadth_first_path(graph, start, target))

    print(
        "\nПояснення:\n"
        "- DFS може знайти довший шлях, бо заглиблюється в один напрямок.\n"
        "- BFS завжди знаходить шлях із мінімальною кількістю переходів."
    )
