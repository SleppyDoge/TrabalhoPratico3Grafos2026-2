from algs4.min_pq import MinPQ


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

