import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "algs4"))

from algs4.edge_weighted_digraph import EdgeWeightedDigraph
from algs4.directed_edge import DirectedEdge
from algs4.dijkstra_sp import DijkstraSP


class Solve:
    def solve(self, entrada):
        n, m, k, arestas = self.parse_entry(entrada)
        grafo = self.build_graph(n, arestas)

        dijkstra = DijkstraSP(grafo, 1, n, k)

        return self.parse_exit(dijkstra.get_result_values())

    def parse_entry(
        self, text: str
    ) -> tuple[int, int, int, list[tuple[int, int, int]]]:
        """
        Args:
            text (str): O texto de entrada da questão
        Returns:
            tuple[int, int, int, list[int, int, int]]: Os dados compactados em uma tupla, sendo:
                - Indice 0: A quantidade de vertices
                - Indice 1: A quantidade de arestas
                - Indice 2: O valor de k
                - Indice 3: Uma lista de cada aresta, sendo para cada elemento:
                    - Indice 0: Vertice de saida da aresta
                    - Indice 1: Vertice de entrada da aresta
                    - Indice 2: Preço da aresta
        """
        text = text.strip()
        lines = text.split("\n")  # Quebra de linhas
        n, m, k = (int(v) for v in lines[0].split(" "))
        arestas = []
        for i in range(1, m + 1):
            a, b, c = lines[i].lstrip(" \n").split(" ")
            arestas.append((int(a), int(b), int(c)))
        return n, m, k, arestas

    def parse_exit(self, saida: list[int]) -> str:
        """Funcao que converte os resultados para o texto a ser imprimido, sem \\n
        Args:
            saida (list[int]): A lista com os menores precos
        Returns:
            str: Texto a ser imprimido para a questao
        """
        return " ".join([str(i) for i in saida])

    def build_graph(self, n, arestas):
        grafo = EdgeWeightedDigraph(n + 1)

        for a, b, c in arestas:
            grafo.add_edge(DirectedEdge(a, b, c))

        return grafo


if __name__ == "__main__":
    entrada = sys.stdin.read()
    print(Solve().solve(entrada))
