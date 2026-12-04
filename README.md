# Avaliação Prática 3

> **Plataforma:** CSES  
> **Problema:** CSES Flight Routes (https://cses.fi/problemset/task/1196)

## Integrantes

| Integrante | Matrícula |
|---|---|
| Miguel Colares | 2422971 |
| Renato Romano | 2426043 |
| Vitor Dantas | 2422969 |



# Descrição do Problema

## Problema

O problema **Flight Routes (CSES 1196)** tem o objetivo de encontrar as K rotas de voo mais baratas entre as cidades de Syrjälä e Metsälä, considerando o custo total dos voos utilizados em cada rota. Uma rota pode passar pela mesma cidade mais de uma vez. Além disso, rotas distintas que possuem o mesmo custo devem ser consideradas separadamente. Diferentemente do problema tradicional de caminho mínimo, que busca apenas a rota de menor custo, o Flight Routes exige encontrar as K rotas mais baratas.

## Entrada

A primeira linha contém três números inteiros:

- `n`: quantidade de cidades;
- `m`: quantidade de voos;
- `k`: quantidade de rotas mais baratas que devem ser encontradas.

As próximas `m` linhas apresentam três números inteiros (`a`, `b`, `c`), em que:

- `a`: cidade de origem do voo;
- `b`: cidade de destino do voo;
- `c`: preço do voo.

A cidade 1 representa Syrjälä e a cidade n representa Metsälä.

## Saída

A saída deve apresentar K números inteiros correspondentes aos custos das K rotas mais baratas, em ordem não decrescente.

## Restrições

| Restrição | Significado |
| --- | --- |
| 2 ≤ n ≤ 10⁵ | O grafo possui entre 2 e 100.000 cidades. |
| 1 ≤ m ≤ 2 × 10⁵ | Existem entre 1 e 200.000 voos. |
| 1 ≤ a, b ≤ n | As cidades de origem e destino devem possuir identificadores válidos. |
| 1 ≤ c ≤ 10⁹ | Cada voo possui um custo positivo de até 1 bilhão. |
| 1 ≤ k ≤ 10 | Devem ser encontradas entre 1 e 10 rotas de menor custo. |

O problema garante a existência de pelo menos K rotas distintas entre a cidade de origem e a cidade de destino.

# Linguagem

A implementação foi desenvolvida em **Python**, utilizando recursos nativos da linguagem.

A biblioteca `heapq` foi utilizada para implementar a fila de prioridade mínima, permitindo organizar as possibilidades de caminhos de acordo com seus custos acumulados.

Também foram utilizadas as bibliotecas `sys` e `time`, respectivamente, para leitura e escrita dos dados e medição de tempo, quando necessário.

# Execução

O programa recebe os dados pela entrada padrão (`stdin`) e apresenta os resultados na saída padrão (`stdout`).

A execução pode ser realizada pelo terminal utilizando:

```bash
uv run main.py
```
Após iniciar a execução, insira os dados de entrada exatamente no formato especificado pelo enunciado, pressionando Enter ao finalizar cada linha. Depois de inserir todos os dados, sinalize o fim da entrada (EOF) para que o programa processe as informações e apresente o resultado.

Como sinalizar o EOF:
- Windows: pressione Ctrl + Z e, em seguida, Enter.
- Linux/macOS: pressione Ctrl + D.

# Modelagem

O problema é modelado como um grafo direcionado e ponderado G = (V, E).

## Vértices

Os vértices representam as cidades do problema.

Cada cidade recebe um identificador numérico, variando de 1 até n.

- Vértice de origem: cidade 1 (Syrjälä).
- Vértice de destino: cidade n (Metsälä).

## Arestas

As arestas representam os voos disponíveis entre as cidades.

Cada aresta possui:

- Uma cidade de origem;
- Uma cidade de destino;
- Um peso correspondente ao preço do voo.

O grafo é direcionado porque a existência de um voo de uma cidade A para uma cidade B não garante a existência de um voo no sentido contrário.

O grafo é ponderado porque cada aresta possui um custo associado.

## Representação

O grafo é representado por meio de uma lista de adjacência. Cada posição da lista representa uma cidade e armazena suas conexões de saída, contendo o destino e o custo de cada voo. Além disso, essa representação permite consultar diretamente os voos disponíveis a partir de determinada cidade.

**Representação da Instância**

Considerando a seguinte entrada:

```text
4 6 3
1 2 1
1 3 3
2 3 2
2 4 6
3 2 8
3 4 1
```

O grafo possui quatro vértices e seis arestas.

Sua representação é:

```mermaid
flowchart LR
    A(("1"))
    B(("2"))
    C(("3"))
    D(("4"))

    A -->|1| B
    A -->|3| C
    B -->|2| C
    B -->|6| D
    C -->|8| B
    C -->|1| D
```

As três (k = 3) rotas mais baratas são:

- 1 → 3 → 4: custo total 4.
- 1 → 2 → 3 → 4: custo total 4.
- 1 → 2 → 4: custo total 7.

# Algoritmo

## Estratégia de Solução

A estratégia utiliza o algoritmo de Dijkstra como base, mas com adaptações para encontrar as K rotas de menor custo entre uma origem e um destino específico. O Dijkstra tradicional encontra apenas o menor caminho para cada vértice. Entretanto, o problema exige encontrar várias rotas, inclusive quando possuem custos iguais. Para solucionar essa limitação, a implementação utiliza uma fila de prioridade mínima, que mantém as possibilidades de caminhos organizadas pelo custo acumulado. Também utiliza um vetor de contagem para controlar quantas vezes cada vértice já foi processado, permitindo considerar diferentes possibilidades de chegada ao mesmo vértice.

## Etapas do Algoritmo

1. **Inicialização:** cria o vetor `count`, a lista `resultados` e a fila de prioridade `pq`.

2. **Inserção inicial:** adiciona a cidade de origem à fila com custo zero.

3. **Seleção do menor custo:** retira da fila a possibilidade de caminho com o menor custo acumulado.

4. **Controle de processamento:** verifica se o vértice já foi processado K vezes. Caso tenha atingido esse limite, a possibilidade é ignorada.

5. **Atualização da contagem:** incrementa a quantidade de vezes que o vértice foi processado.

6. **Verificação do destino:** se o vértice atual for o destino, seu custo é armazenado na lista de resultados.

7. **Expansão dos caminhos:** percorre as arestas que saem do vértice atual e insere na fila as novas possibilidades de caminhos.

8. **Finalização:** encerra quando encontra K rotas até o destino e retorna os custos encontrados.

# Implementação de Referência

## Código-Fonte

A implementação principal está organizada na função `DijkstraSP()`, responsável pelo processamento das possibilidades de caminhos.

O código também possui funções auxiliares:

- `parse_entry()`: interpreta os dados de entrada e constrói a lista de adjacência.
- `solve()`: coordena a execução do algoritmo.
- `parse_exit()`: transforma os resultados em uma sequência de números para a saída.

A fila de prioridade é implementada utilizando a biblioteca nativa `heapq` do Python.

## Correspondência entre Algoritmo e Código

| Elemento | Implementação | Responsabilidade |
| --- | --- | --- |
| Vetor de contagem | `count` | Controla quantas vezes cada vértice foi processado. |
| Lista de resultados | `resultados` | Armazena os custos das rotas encontradas. |
| Fila de prioridade | `pq` | Organiza as possibilidades de caminhos pelo custo. |
| Inserção | `heapq.heappush()` | Adiciona uma nova possibilidade à fila. |
| Remoção | `heapq.heappop()` | Retira a possibilidade de menor custo. |
| Expansão | `for e in g_adj[v]` | Percorre as arestas que saem do vértice atual. |
| Controle de rotas | `count[t] < k` | Verifica se ainda faltam rotas a encontrar. |

## Decisões de Implementação

A utilização de uma fila de prioridade mínima permite que o algoritmo sempre processe primeiro a possibilidade de caminho com menor custo acumulado.

O vetor `count` foi utilizado para permitir que um mesmo vértice seja processado mais de uma vez, respeitando o limite K.

Dessa forma, o algoritmo consegue considerar diferentes rotas que passam pelos mesmos vértices, sem limitar o processamento apenas à menor distância conhecida.

Outra decisão foi armazenar o custo e o identificador do vértice em um único número inteiro:

```python
novo_custo * (g_size + 1) + to
```

Essa codificação permite utilizar o `heapq` para organizar as possibilidades primeiro pelo custo e, em caso de empate, pelo identificador do vértice.

# Alterações em Relação à Implementação de Referência

A implementação original de Dijkstra foi desenvolvida para encontrar o menor caminho entre uma origem e os demais vértices do grafo.

Entretanto, essa abordagem não atende diretamente ao problema Flight Routes, que exige encontrar as K rotas mais baratas.

As principais adaptações foram:

- Substituição da estrutura `IndexMinPQ` por uma fila de prioridade mínima utilizando `heapq`.
- Adição dos parâmetros `t` e `k`, que representam o destino e a quantidade de rotas desejadas.
- Criação do vetor `count` para controlar quantas vezes cada vértice foi processado.
- Criação da lista `resultados` para armazenar os custos das rotas encontradas.
- Alteração da lógica de relaxamento: em vez de atualizar somente a menor distância conhecida, o algoritmo insere novas possibilidades de caminhos na fila.
- Inclusão de uma condição de encerramento após encontrar as K rotas.

Essas alterações permitem que diferentes possibilidades de chegada ao mesmo vértice sejam consideradas, possibilitando encontrar as K rotas de menor custo.

# Análise de Complexidade

Considere:

- V: número de vértices (cidades).
- E: número de arestas (voos).

## Complexidade de tempo

A complexidade de tempo é:

**O(V + E + E log E)**

- **V:** representa a criação das estruturas associadas aos vértices.
- **E:** representa a leitura, o armazenamento e a análise das arestas.
- **log E:** representa o custo de reorganização da fila de prioridade durante as operações de inserção e remoção.

O logaritmo aparece porque a fila utiliza um heap binário. Para manter o menor custo na primeira posição, a estrutura precisa reorganizar seus elementos durante as operações.

## Complexidade de espaço

A complexidade de espaço é:

**O(V + E)**

- **V:** representa o armazenamento dos vértices e do vetor de contagem.
- **E:** representa o armazenamento das arestas e das possibilidades de caminhos mantidas na fila de prioridade.

# Evidência de Accepted

A captura de tela foi armazenada na pasta evidências com o `accepeted.jpeg`.

# Conclusão

O desenvolvimento da solução permitiu compreender a aplicação do algoritmo de Dijkstra em problemas de caminhos mínimos e suas limitações quando é necessário encontrar mais de uma rota. A partir das adaptações realizadas, foi possível utilizar uma fila de prioridade para organizar diferentes possibilidades de caminhos e um vetor de contagem para permitir múltiplos processamentos dos vértices. Dessa forma, a solução atende à proposta do problema Flight Routes, considerando rotas distintas, inclusive quando apresentam o mesmo custo. Além disso, o trabalho permitiu aprofundar o entendimento sobre grafos direcionados e ponderados, listas de adjacência, filas de prioridade e análise de complexidade de algoritmos.