import sys
 
class EdgeWeightedDigraph:
    def __init__(self, v=0, **kwargs):
        self.V = v
        self.E = 0
        self.adj = [Bag() for _ in range(self.V)]

        if 'file' in kwargs:
            # init a digraph by a file input
            in_file = kwargs['file']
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

class MinPQ:

    def __init__(self):
        self.pq = []

    def insert(self, v):
        self.pq.append(v)
        self.swim(len(self.pq) - 1)

    def min(self):
        return self.pq[0]

    def del_min(self, ):
        m = self.pq[0]
        self.pq[0], self.pq[-1] = self.pq[-1], self.pq[0]
        self.pq.pop()
        self.sink(0)
        return m

    def is_empty(self, ):
        return not self.pq

    def size(self, ):
        return len(self.pq)

    def swim(self, k):
        while k > 0 and self.pq[(k - 1) // 2] > self.pq[k]:
            self.pq[k], self.pq[
                (k - 1) // 2] = self.pq[(k - 1) // 2], self.pq[k]
            k = (k - 1) // 2

    def sink(self, k):
        N = len(self.pq)

        while 2 * k + 1 <= N - 1:
            j = 2 * k + 1
            if j < N - 1 and self.pq[j] > self.pq[j + 1]:
                j += 1

            if not self.pq[j] < self.pq[k]:
                break

            self.pq[k], self.pq[j] = self.pq[j], self.pq[k]
            k = j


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
        self.pq = MinPQ()

        self.pq.insert((0, s))

        while not self.pq.is_empty():
            custo, v = self.pq.del_min()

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
                self.pq.insert((novo_custo, w))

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
