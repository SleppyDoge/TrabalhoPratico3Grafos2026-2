import sys
import heapq
from time import perf_counter

def DijkstraSP(g_size: int, g_adj:list[list[tuple[int, int, int]]], s, t, k):
    count = [0] * g_size
    resultados = []
    pq = []

    heapq.heappush(pq, 0 * (g_size + 1) + s)

    while len(pq) > 0 and count[t] < k:
        value = heapq.heappop(pq)
        v = value % (g_size + 1)
        custo = (value - v) // (g_size + 1)

        if count[v] >= k:
            continue

        count[v] += 1

        if v == t:
            resultados.append(custo)

            if count[t] == k:
                break
        # relax
        for e in g_adj[v]:
            to, weight = e

            if count[to] < k:
                novo_custo = custo + weight
                heapq.heappush(pq, novo_custo * (g_size + 1) + to)
    return resultados



def solve(entrada):
    n, m, k, arestas = parse_entry(entrada)
    result = DijkstraSP(n + 1, arestas, 1, n, k)
    return parse_exit(result)

def parse_entry(buffer: bytes):
    entrada = map(int, buffer)
    n, m, k = next(entrada), next(entrada), next(entrada)
    arestas = [[] for _ in range(n + 1)]
    for _ in range(m):
        a, b, c = next(entrada), next(entrada), next(entrada)
        arestas[a].append((b, c))
    return n, m, k, arestas

def parse_exit(saida: list[int]) -> str:
    """Funcao que converte os resultados para o texto a ser imprimido, sem \\n
    Args:
        saida (list[int]): A lista com os menores precos
    Returns:
        str: Texto a ser imprimido para a questao
    """
    return " ".join([str(i) for i in saida])


if __name__ == "__main__":
    entrada = sys.stdin.buffer.read().split()
    sys.stdout.write(solve(entrada))
