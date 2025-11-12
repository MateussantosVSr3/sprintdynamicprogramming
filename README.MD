# 🎒 ✨💰 CHECKPOINT 6: O DESAFIO DA MOCHILA 0/1

**CURSO:** ENGENHARIA DE SOFTWARE  
**DISCIPLINA:** DYNAMIC PROGRAMMING  
**PROFESSOR:** Marcelo Amorim

---

## 👥 Integrantes do Grupo

* **RA:** 558436 - **Nome:** Mateus dos Santos da Silva
* **RA:** 556384 - **Nome:** André Giovane De Maria
* **RA:** 557132 - **Nome:** Nickolas Moreno Cardoso
* **RA:** 556403 - **Nome:** Renato Luiz Cordão

---

## 1. Introdução e Contextualização do Problema

### O Problema da Mochila

O **Problema da Mochila 0/1 (Knapsack Problem)** é um problema clássico de otimização combinatória. O cenário é o seguinte: dado um conjunto de itens, cada um com um peso (p<sub>i</sub>) e um valor (v<sub>i</sub>), e uma mochila com capacidade de carga máxima (W), qual é o subconjunto de itens que podemos escolher para maximizar o valor total, sem que a soma de seus pesos exceda a capacidade W?

A premissa "0/1" é a restrição crucial: para cada item, temos apenas duas opções:
1.  **0:** Não incluir o item na mochila.
2.  **1:** Incluir o item (inteiro) na mochila.

Não é permitido pegar frações de itens ou múltiplas cópias do mesmo item.

### Natureza do Problema: Problema de Otimização

Este é um **Problema de Otimização** porque, de um vasto universo de soluções *possíveis* (todas as combinações de itens), estamos buscando a *melhor* solução (aquela com o valor máximo) que também seja uma solução *viável* (aquela cuja soma dos pesos não ultrapassa W).

### Definição de Programação Dinâmica (PD)

**Programação Dinâmica (PD)** é uma técnica de design de algoritmos usada para resolver problemas complexos, decompondo-os em subproblemas mais simples e menores. Ela é aplicável quando o problema exibe dois pilares fundamentais:

1.  **Subestrutura Ótima:**
    A solução ótima para o problema principal pode ser construída a partir das soluções ótimas de seus subproblemas. No caso da mochila, o valor máximo para `N` itens e capacidade `W` depende do valor máximo que poderíamos obter com `N-1` itens e capacidade `W` (se não incluirmos o item `N`) ou com `N-1` itens e capacidade `W - peso[N]` (se incluirmos o item `N`).

2.  **Subproblemas Sobrepostos:**
    Uma solução recursiva ingênua para o problema acabaria resolvendo os mesmos subproblemas repetidamente. Por exemplo, o valor ótimo para `5` itens e capacidade `10` pode ser necessário para calcular tanto o valor de `6` itens / cap `12` quanto o de `7` itens / cap `15`. A PD (ou Memoização) armazena a solução para o subproblema `(5, 10)` na primeira vez que é calculado, reutilizando-a instantaneamente nas próximas chamadas, o que transforma uma complexidade exponencial em polinomial.

---

## 2. Análise Detalhada das Abordagens

### Função 1: Estratégia Gulosa (Iterativa) - `knapsack_greedy`

* **Conceito:** A estratégia gulosa (ou *greedy*) tenta construir a solução ótima fazendo a escolha localmente ótima em cada etapa. Para o problema da mochila, a heurística mais comum é calcular a proporção `valor/peso` para cada item, ordenar os itens por essa proporção (do maior para o menor) e, em seguida, adicionar itens à mochila nessa ordem, pulando apenas aqueles que não cabem.

* **Análise Crítica (Por que falha):** Esta abordagem é "míope". Ela **não garante** a solução ótima para o Problema 0/1 (embora funcione para o Problema da Mochila Fracionária). A escolha localmente ótima (o item com a melhor proporção) pode "ocupar" um espaço na mochila que seria mais eficientemente utilizado por uma combinação de itens com proporções ligeiramente piores, mas que, juntos, somam um valor total maior.

* **Demonstração (Fracasso):**
    Vamos usar um caso de teste clássico: `W = 50`
    * Item A: Peso 10, Valor 60 (Proporção: 6.0)
    * Item B: Peso 20, Valor 100 (Proporção: 5.0)
    * Item C: Peso 30, Valor 120 (Proporção: 4.0)

    1.  **Solução Gulosa (errada):**
        * Pega o Item A (melhor proporção). Valor = 60. Capacidade restante = 40.
        * Pega o Item B (segunda melhor). Valor = 60 + 100 = 160. Capacidade restante = 20.
        * Não pode pegar o Item C (peso 30 > 20).
        * **Resultado Guloso: 160**

    2.  **Solução Ótima (correta):**
        * Pega o Item B (Peso 20).
        * Pega o Item C (Peso 30).
        * Peso total = 50. Valor total = 100 + 120 = 220.
        * **Resultado Ótimo: 220**

* **Complexidade:**
    * **Tempo:** `Θ(N log N)`, dominado pela etapa de ordenação dos itens.

### Função 2: Recursiva Pura (Ingênua) - `knapsack_recursive`

* **Conceito:** Esta é a abordagem de força bruta. Para cada item, a função explora recursivamente duas ramificações:
    1.  Incluir o item (e subtrair seu peso da capacidade restante).
    2.  Não incluir o item (e manter a capacidade restante).
    O resultado é o máximo entre essas duas escolhas. O caso base é quando não há mais itens (n=0) ou não há mais capacidade (W=0), retornando valor 0.

* **Análise de Desempenho (Árvore de Recursão):**
    Essa abordagem gera uma árvore de recursão binária, onde cada nível `i` representa a decisão para o item `i`. A profundidade da árvore é `N` (o número de itens).
    O problema são os **subproblemas sobrepostos**. O estado `_knapsack_rec(n=3, W=10)` (valor ótimo para os 3 primeiros itens com cap 10) pode ser chamado de múltiplos caminhos diferentes na árvore (por exemplo, se decidimos *não* pegar o item 4, ou se decidimos *não* pegar o item 5 e *sim* o 4, mas ele não coube). Isso leva a um recálculo massivo e desnecessário.

* **Complexidade:**
    * **Tempo:** `Θ(2^N)`. Cada um dos `N` itens tem 2 escolhas, levando a uma complexidade exponencial. É inaceitável para `N`s grandes.

### Função 3: Recursiva com Memoização (Top-Down) - `knapsack_memoization`

* **Conceito:** A Memoização é uma técnica de otimização que armazena os resultados de chamadas de função caras (subproblemas) e retorna o resultado em cache quando a mesma entrada ocorre novamente.
    Na prática, pegamos a Função 2 (Recursiva Pura) e adicionamos um *cache* (um dicionário `memo` ou uma matriz). A chave do cache é o estado do subproblema: `(n_itens, W_restante)`.
    * **Antes** de calcular: Verificamos se `(n_itens, W_restante)` está no `memo`. Se sim, retornamos o valor salvo.
    * **Depois** de calcular: Armazenamos o `resultado` no `memo` antes de retorná-lo.

* **Ligação com a PD:** Esta é uma forma de Programação Dinâmica. É chamada de **Top-Down** porque começa com o problema principal (`N`, `W`) e desce recursivamente para os subproblemas menores, preenchendo o cache conforme avança.

* **Melhoria na Eficiência:** A memoização "poda" a árvore de recursão. Qualquer ramificação que leve a um estado já calculado é instantaneamente interrompida, e seu valor retornado. Isso elimina o reprocessamento dos subproblemas sobrepostos.

* **Complexidade:**
    * **Tempo:** `Θ(N * W)`. O número de estados (subproblemas) únicos é `N` (itens) * `W` (capacidades). Graças ao cache, cada estado é calculado no máximo uma vez.

### Função 4: Programação Dinâmica (Bottom-Up) - `knapsack_dp`

* **Conceito:** Esta é a abordagem de PD "clássica", também chamada de Tabulação. Em vez de usar recursão (Top-Down), construímos a solution de forma iterativa (Bottom-Up).
    Criamos uma tabela (matriz) `dp[n+1][W+1]`, onde `dp[i][w]` armazena o **valor máximo possível usando os `i` primeiros itens com uma capacidade exata de `w`**.

* **Fluxo do Algoritmo:**
    1.  A tabela é inicializada com zeros (0 itens ou cap 0 = valor 0).
    2.  Iteramos pela tabela, linha por linha (`i` de 1 a `n`) e coluna por coluna (`w` de 1 a `W`).
    3.  Para cada célula `dp[i][w]`, decidimos qual é o valor máximo:
        * **Se o item `i` não couber** (`peso[i-1] > w`): Não podemos incluí-lo. O valor máximo é o mesmo que sem ele.
            `dp[i][w] = dp[i-1][w]` (copia o valor da linha de cima).
        * **Se o item `i` couber:** Temos duas escolhas:
            1.  **Não incluir** o item `i`: `dp[i-1][w]`
            2.  **Incluir** o item `i`: `valores[i-1] + dp[i-1][w - pesos[i-1]]`
            `dp[i][w]` será o `max()` dessas duas escolhas.
    4.  A solução final é o valor na última célula: `dp[n][W]`.

* **Vantagem sobre Memoização:** Embora a complexidade teórica seja a mesma, a abordagem Bottom-Up (iterativa) geralmente tem uma pequena vantagem de performance. Ela elimina o *overhead* (custo) das chamadas de função recursivas e evita o risco de estourar o limite de recursão da linguagem (Stack Overflow) em problemas com `N` muito grande.

* **Complexidade:**
    * **Tempo:** `Θ(N * W)`, pois precisamos preencher cada célula da tabela `(N+1) * (W+1)`.
    * **Espaço:** `Θ(N * W)` para armazenar a tabela DP.

---

## 3. Conclusão

### Resumo Comparativo

| Abordagem | Implementação | Complexidade de Tempo | Garante Ótimo? |
| :--- | :--- | :--- | :--- |
| 1. Gulosa | Iterativa | `Θ(N log N)` | **Não** |
| 2. Recursiva Pura | Recursiva | `Θ(2^N)` | Sim |
| 3. Memoização | Recursiva (Top-Down) | `Θ(N * W)` | Sim |
| 4. PD Tabulação | Iterativa (Bottom-Up) | `Θ(N * W)` | Sim |

### Escolha Ótima

Tanto a **Memoização (Top-Down)** quanto a **PD Bottom-Up** são as abordagens mais eficientes e robustas para o Problema da Mochila 0/1. Ambas têm a mesma complexidade de tempo pseudo-polinomial `Θ(N * W)`.

A **PD Bottom-Up (Função 4)** é frequentemente preferida em implementações de produção por ser iterativa, o que evita a sobrecarga de chamadas recursivas e o risco de *stack overflow*.

### Reflexão

Este checkpoint demonstra o poder da Programação Dinâmica. Confrontados com um problema que, em sua forma ingênua (Função 2), tem complexidade exponencial `O(2^N)`, a identificação da **subestrutura ótima** e dos **subproblemas sobrepostos** nos permite aplicar técnicas de PD (Funções 3 e 4).

Ao armazenar e reutilizar soluções de subproblemas, transformamos um problema intratável (exponencial) em um problema tratável (pseudo-polinomial, `O(N * W)`), capaz de ser resolvido eficientemente para instâncias muito maiores do problema.