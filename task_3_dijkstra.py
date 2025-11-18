"""Реалізація алгоритму Дейкстри для мережі музеїв Києва."""

from typing import Dict, List, Optional, Tuple
import networkx as nx
from graph_builder import create_kyiv_museums_graph


def dijkstra_shortest_paths(
    graph: nx.Graph, start_node: str
) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """
    Обчислює найкоротші шляхи (за часом ходьби) від start_node до всіх інших музеїв.

    Args:
        graph: Граф музеїв з вагами 'time'.
        start_node: Музей, з якого починаємо обчислення.

    Returns:
        distances: мінімальний час до кожного музею.
        parents: попередня вершина у найкоротшому шляху.
    """
    distances: Dict[str, float] = {node: float("inf") for node in graph.nodes()}
    parents: Dict[str, Optional[str]] = {node: None for node in graph.nodes()}
    visited: set[str] = set()

    distances[start_node] = 0.0

    while len(visited) < len(graph.nodes()):
        # Вибір невідвіданої вершини з мінімальною поточною відстанню
        current = min(
            (node for node in graph.nodes() if node not in visited),
            key=lambda node: distances[node],
            default=None,
        )

        if current is None or distances[current] == float("inf"):
            break

        visited.add(current)

        # Оновлюємо відстані до сусідніх музеїв
        for neighbor in graph.neighbors(current):
            weight = graph[current][neighbor]["time"]
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parents[neighbor] = current

    return distances, parents


def reconstruct_path(
    parents: Dict[str, Optional[str]], start_node: str, target_node: str
) -> Optional[List[str]]:
    """
    Відновлює найкоротший шлях до музею target_node.

    Args:
        parents: Словник з інформацією про попередні вершини.
        start_node: Початковий музей.
        target_node: Кінцевий музей.

    Returns:
        Список музеїв — найкоротший шлях, або None.
    """
    if parents.get(target_node) is None and target_node != start_node:
        return None

    path: List[str] = []
    current: Optional[str] = target_node

    while current is not None:
        path.append(current)
        if current == start_node:
            break
        current = parents[current]

    return list(reversed(path))


if __name__ == "__main__":
    graph = create_kyiv_museums_graph()
    start = "Art Museum"
    target = "WW2 Museum"

    distances, parents = dijkstra_shortest_paths(graph, start)

    print("=== Найкоротші часи ходьби від Art Museum ===")
    for museum, time in distances.items():
        print(f"{start} → {museum}: {time} хв")

    print("\n=== Приклад найкоротшого шляху ===")
    path = reconstruct_path(parents, start, target)
    print(f"Найкоротший шлях {start} → {target}: {path}")
    print(f"Час у дорозі: {distances[target]} хв")

    print(
        "\nПояснення:\n"
        "Алгоритм Дейкстри враховує вагу ребер ('time') — тобто час ходьби.\n"
        "На відміну від BFS, він мінімізує не кількість переходів, а сумарний час."
    )
