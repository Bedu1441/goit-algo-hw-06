"""Модуль для створення та візуалізації графа мережі музеїв Києва."""

from typing import Dict, Tuple
import matplotlib.pyplot as plt
import networkx as nx


def create_kyiv_museums_graph() -> nx.Graph:
    """
    Створює неорієнтований граф, який моделює мережу музеїв міста Києва.

    Вершини:
        Музеї Києва.
    Ребра:
        Можливі пішохідні маршрути між музеями.
    Вага ребра:
        Орієнтовний час ходьби в хвилинах (атрибут 'time').

    Returns:
        nx.Graph: Створений граф з вершинами-музеями та вагами ребер.
    """
    graph = nx.Graph()

    # Додаємо вершини — музеї Києва (скорочені англомовні назви для зручності на графіку)
    museums = [
        "Art Museum",              # Національний художній музей України
        "Mystetskyi Arsenal",      # Мистецький Арсенал
        "WW2 Museum",              # Музей історії України у Другій світовій війні
        "Natural History Museum",  # Національний науково-природничий музей
        "History of Kyiv Museum",  # Музей історії міста Києва
        "PinchukArtCentre",        # PinchukArtCentre
        "Shevchenko Museum",       # Музей Тараса Шевченка
    ]
    graph.add_nodes_from(museums)

    # Створюємо словник ребер з орієнтовним часом пішої ходьби (умовні значення, хвилини)
    connections: Dict[Tuple[str, str], int] = {
        ("Art Museum", "Mystetskyi Arsenal"): 15,
        ("Art Museum", "History of Kyiv Museum"): 10,
        ("Art Museum", "PinchukArtCentre"): 12,
        ("History of Kyiv Museum", "PinchukArtCentre"): 8,
        ("PinchukArtCentre", "Shevchenko Museum"): 8,
        ("Shevchenko Museum", "Natural History Museum"): 7,
        ("History of Kyiv Museum", "Natural History Museum"): 10,
        ("Mystetskyi Arsenal", "WW2 Museum"): 25,
        ("WW2 Museum", "Natural History Museum"): 30,
    }

    # Додаємо ребра до графа з атрибутом 'time'
    for (museum_a, museum_b), time in connections.items():
        graph.add_edge(museum_a, museum_b, time=time)

    return graph


def print_basic_info(graph: nx.Graph) -> None:
    """
    Виводить базову інформацію про граф музеїв Києва:
    - кількість вершин (музеїв),
    - кількість ребер (пішохідних маршрутів),
    - степінь кожної вершини,
    - час ходьби між музеями.

    Args:
        graph: Граф для аналізу.
    """
    print("=== Основна інформація про граф музеїв Києва ===")
    print(f"Кількість музеїв (вершин): {graph.number_of_nodes()}")
    print(f"Кількість маршрутів (ребер): {graph.number_of_edges()}")

    print("\nСтепені вершин (кількість маршрутів з музею):")
    for node, degree in graph.degree():
        print(f"  {node}: степінь {degree}")

    print("\nМаршрути між музеями з часом ходьби:")
    for museum_a, museum_b, data in graph.edges(data=True):
        time = data.get("time", None)
        if time is not None:
            print(f"  {museum_a} — {museum_b}: {time} хв")
        else:
            print(f"  {museum_a} — {museum_b}")


def visualize_graph(graph: nx.Graph) -> None:
    """
    Візуалізує граф мережі музеїв Києва.

    Підписи вершин:
        Назви музеїв.
    Підписи ребер:
        Час ходьби у хвилинах.

    Args:
        graph: Граф, який потрібно візуалізувати.
    """
    # Обчислюємо розташування вершин для візуалізації (spring_layout дає «гарну» схему)
    positions = nx.spring_layout(graph, seed=42)

    # Малюємо вершини та ребра
    plt.figure(figsize=(9, 7))
    nx.draw(
        graph,
        positions,
        with_labels=True,
        node_size=1500,
        font_size=9,
    )

    # Підписи ваг ребер (час ходьби)
    edge_labels = {
        (a, b): f"{data['time']} хв"
        for a, b, data in graph.edges(data=True)
        if "time" in data
    }
    nx.draw_networkx_edge_labels(graph, positions, edge_labels=edge_labels)

    plt.title("Мережа музеїв Києва — приклад графа")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    museums_graph = create_kyiv_museums_graph()
    print_basic_info(museums_graph)
    visualize_graph(museums_graph)
