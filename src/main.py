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

    def build_graph(self, n, arestas):
        grafo = EdgeWeightedDigraph(n + 1)

        for a, b, c in arestas:
            grafo.add_edge(DirectedEdge(a, b, c))

        return grafo

    def parse_entry(self, text):
        dados = iter(map(int, text.split()))

        n = next(dados)
        m = next(dados)
        k = next(dados)

        arestas = []

        for _ in range(m):
            a = next(dados)
            b = next(dados)
            c = next(dados)

            arestas.append((a, b, c))

        return n, m, k, arestas

    def parse_exit(self, saida):
        return " ".join(map(str, saida))


if __name__ == "__main__":
    entrada = sys.stdin.read()
    print(Solve().solve(entrada))
