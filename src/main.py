import sys
import heapq
from time import perf_counter


class Node:
    def __init__(self, item, next_node):
        self.item = item
        self.next = next_node


class LinkIterator:
    def __init__(self, current):
        self.current = current

    def __next__(self):
        if self.current is None:
            raise StopIteration()
        else:
            item = self.current.item
            self.current = self.current.next
            return item


class Bag:
    def __init__(self):
        self.first = None
        self.n = 0

    def __str__(self):
        return " ".join(str(i) for i in self)

    def __iter__(self):
        return LinkIterator(self.first)

    def size(self):
        return self.n

    def is_empty(self):
        return self.first is None

    def add(self, item):
        oldfirst = self.first
        self.first = Node(item, oldfirst)
        self.n += 1


class EdgeWeightedDigraph:
    def __init__(self, v=0, **kwargs):
        self.V = v
        self.E = 0
        self.adj = [Bag() for _ in range(self.V)]

        if "file" in kwargs:
            # init a digraph by a file input
            in_file = kwargs["file"]
            self.V = int(in_file.readline())
            self.adj = [Bag() for _ in range(self.V)]
            E = int(in_file.readline())
            for i in range(E):
                v, w, weight = in_file.readline().split()
                self.add_edge(DirectedEdge(int(v), int(w), float(weight)))

    def __str__(self):
        s = "%d vertices, %d edges\n" % (self.V, self.E)
        for i in range(self.V):
            adjs = " ".join([str(x) for x in self.adj[i]])
            s += "%d: %s\n" % (i, adjs)
        return s

    def add_edge(self, e):
        self.adj[e.From()].add(e)
        self.E += 1

    def edges(self):
        edges = []
        for v in range(self.V):
            for e in self.adj[v]:
                edges.append(e)
        return edges


class DirectedEdge:
    def __init__(self, v, w, weight):
        self.v = v
        self.w = w
        self.weight = weight

    def __str__(self):
        return "%d->%s %.5f" % (self.v, self.w, self.weight)

    def __lt__(self, other):
        return self.weight < other.weight

    def __gt__(self, other):
        return self.weight > other.weight

    def From(self):
        return self.v

    def To(self):
        return self.w


class DijkstraSP:
    def __init__(self, g, s, t, k):
        self.count = [0] * g.V
        self.resultados = []
        self.pq = []

        heapq.heappush(self.pq, (0, s))

        while len(self.pq) > 0:
            custo, v = heapq.heappop(self.pq)

            if self.count[v] >= k:
                continue

            self.count[v] += 1

            if v == t:
                self.resultados.append(custo)

                if self.count[t] == k:
                    break

            self.relax(g, v, custo, k)

    def relax(self, g, v, custo, k):
        for e in g.adj[v]:
            w = e.To()

            if self.count[w] < k:
                novo_custo = custo + e.weight
                heapq.heappush(self.pq, (novo_custo, w))

    def get_result_values(self):
        return self.resultados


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
