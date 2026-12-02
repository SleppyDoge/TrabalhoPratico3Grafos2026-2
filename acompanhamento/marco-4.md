# **Marco 4 - Adaptação do algoritmo e testes**

## Implementações com algs4 e suas adaptações

Para a resolução do problema CSES Flight Routes, focado em caminho mínimo, foram utilizados alguns algoritmos do algs4. Alguns tiveram modificações para a simplificação e adaptação ao problema. A seguir será dito cada algoritmo usado e se foi modificado ou não. Se foi modificado, terá uma descrição de como foi e o do porquê da modificação ter sido feita.

- ### `directed_edge.py`

Responsável por representar uma aresta direcionada do grafo com três atributos: vértice de origem (v), vértice de destino (w) e peso (weight). Ele representa cada voo entre duas cidades, armazenando o custo da viagem. Permite que o algoritmo consulte a origem, o destino e o preço de cada voo.

Não sofreu modificações. Foi utilizado o código original da biblioteca `algs4`.

- ### `edge_weighted_digraph.py`

Responsável por construir um grafo direcionado e ponderado utilizando listas de adjacência. Cada vértice possui uma estrutura `Bag` que armazena as arestas que saem dele. Representa a malha de voos entre as cidades e permite consultar quais voos estão disponíveis a partir de determinada cidade e seus respectivos custos.

Não sofreu modificações. Foi utilizado o código original da biblioteca `algs4`.

- ### `bag.py`

Armazena elementos por meio de uma lista encadeada com operações de adicionar, verificação de tamanho e percursão entre os elementos. Traduzindo para o problema: ele armazena as arestas de cada vértice do grafo, permitindo organizar os voos que partem de cada cidade e disponibilizá-los para o algoritmo de busca.

Não sofreu modificações. Foi utilizado o código original da biblioteca `algs4`.

- ### `min_pq.py`

Implementa uma fila de prioridade mínima (Min Priority Queue) utilizando uma estrutura de dados chamada _Min Heap_. Os elementos são organizados de maneira que o menor valor permaneça na primeira posição, permitindo sua remoção de maior prioridade. Para o problema, ele tem a função de organizar as possibilidades de caminhos de acordo com seus custos acumulados, processando primeiro os caminhos de menor custo e encontrando os K menores resultados.

**Modificação:**
Sofreu uma pequena modificação no método del_min(). Na implementação original, a remoção do último elemento era realizada com self.pq = self.pq[:-1]. Na versão modificada, foi utilizado self.pq.pop(), que remove diretamente o último elemento da lista, evitando a criação de uma nova lista e tornando essa operação mais eficiente.

- ### `dijkstra_sp.py`

Implementa o algoritmo de Dijkstra, originalmente utilizado para encontrar os menores caminhos entre um vértice de origem e os demais vértices de um grafo. A versão utilizada foi adaptada para encontrar os K caminhos de menor custo entre uma origem e um destino específico.

Ele é o principal algoritmo da solução. Utiliza uma fila de prioridade para processar as possibilidades de caminhos em ordem crescente de custo. Armazena os resultados encontrados até atingir a quantidade K solicitada.

**Modificação**

Sofreu modificações significativas em relação à implementação original de Dijkstra:

- Foram adicionados os parâmetros t (destino) e k (quantidade de caminhos desejados).
- Foi criado o vetor count para controlar quantas vezes cada vértice foi processado.
- Foi criada a lista resultados para armazenar os custos dos caminhos encontrados.
- A fila IndexMinPQ foi substituída por MinPQ, permitindo armazenar múltiplas possibilidades de chegada ao mesmo vértice.
- O método relax() foi alterado para inserir novas possibilidades de caminhos na fila, em vez de atualizar somente a menor distância conhecida.
- Foi adicionada uma condição de encerramento quando os K resultados são encontrados.
- Foi criado o método get_result_values() para retornar os custos armazenados.


## Complexidade

A complexidade do algoritmo está relacionada principalmente à quantidade de vértices, arestas e ao valor de K, que representa a quantidade de caminhos de menor custo desejados. Então, nesse caso:

De maneira simplificada, a complexidade de tempo seria:

**$O(V + E + KE\log(KE))$**

- V: quantidade de vértices do grafo.
- E: quantidade de arestas do grafo.
- K: quantidade de rotas de menor custo que devem ser encontradas.

Cada vértice pode ser processado até K vezes. Consequentemente, cada uma de suas arestas pode ser analisada até K vezes. As operações de inserção e remoção da fila de prioridade possuem custo logarítmico.

Já a complexidade de espaço seria:

**$O(V + E + KE)$**

O espaço é utilizado pelo armazenamento do grafo, pelo vetor de contagem dos vértices, pela lista de resultados e pela fila de prioridade, que pode armazenar múltiplas possibilidades de caminhos.