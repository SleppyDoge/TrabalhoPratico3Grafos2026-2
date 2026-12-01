""" "
Para funcionar, deve-se seguir a seguinte estrutura:
1. Criar o grafo
2. Adicionar as arestas
3. Criar estruturas de count, fila de prioridade (vertice.to, custoAcumulado)
4. Rodar com a seguinte ordem:
    1. Adicionar o vertice 1 na fila com custo 0
    2. Enquanto o count do ultimo for menor que k e (ainda existir elementos na fila?):
        - Pegar elemento da fila
        - Para cada aresta que sai dele:
            - aumentar o count do vertice que chega em 1
            se nao for a ultima:
            - adiciona o vertice com custo acumulado na fila
            se for:
            - adicionar o custo a uma lista de resultados
"""

from typing import Protocol


# Essas classes de protocolo é apenas para dizer que o que estiver no lugar tem de ter o método definido:
class Graph(Protocol):
    def solve(self) -> None: ...
    def get_result_values(self) -> list[int]: ...


class Solve:
    def solve(self, entrada: str) -> str:
        """Função principal que resolve o problema, recebendo entrada e entregando saida
        Args:
            entrada (str): O texto que será recebido pelo terminal

        Returns:
            str: O valor que deve ser impresso no terminal para resolver a questão
        """
        n, m, k, arestas = self.parse_entry(entrada)
        grafo = self.build_graph(n, k, arestas)
        grafo.solve()
        resultado = grafo.get_result_values()
        return self.parse_exit(resultado)

    def build_graph(
        self, vertices: int, k_value: int, edges: list[tuple[int, int, int]]
    ) -> Graph: ...

    def parse_entry(
        self, text: str
    ) -> tuple[int, int, int, list[tuple[int, int, int]]]:
        """Funcao que converte o texto de entrada em valores uteis
        Args:
            entrada (str): Texto da entrada para ser formatado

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
