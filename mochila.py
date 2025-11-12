# -*- coding: utf-8 -*-
import sys

# Aumentando o limite de recursão para as funções recursivas
# O padrão (1000) pode ser baixo para a recursão pura
sys.setrecursionlimit(2000)

"""
Implementação de quatro abordagens para o Problema da Mochila 0/1.

Curso: Engenharia de Software
Disciplina: Dynamic Programming
Checkpoint 6
"""

# Função 1: Estratégia Gulosa (Iterativa)

def knapsack_greedy(pesos, valores, W):
    """
    Resolve (de forma INEXATA) o problema da mochila 0/1 usando uma
    estratégia gulosa baseada na proporção valor/peso.

    ATENÇÃO: Esta abordagem NÃO garante a solução ótima para o
    problema 0/1, mas sim para o "Problema da Mochila Fracionária".

    Parâmetros:
    pesos (list): Lista de pesos dos itens.
    valores (list): Lista de valores dos itens.
    W (int): Capacidade máxima da mochila.

    Retorno:
    int: O valor total (não-ótimo) calculado pela heurística gulosa.

    Complexidade Teórica:
    - O(N log N): Devido à ordenação dos itens pela proporção.
    - Ω(N log N): A ordenação é o passo dominante.
    - Θ(N log N): Complexidade de tempo principal.
    """
    n = len(pesos)
    # Criar uma lista de tuplas (proporção, peso, valor, indice)
    itens = []
    for i in range(n):
        if pesos[i] > 0:
            proporcao = valores[i] / pesos[i]
            itens.append((proporcao, pesos[i], valores[i], i))
        
    # Ordenar os itens pela proporção (decrescente)
    itens.sort(key=lambda x: x[0], reverse=True)

    valor_total = 0
    peso_total = 0

    # Itera sobre os itens ordenados e os adiciona se couberem
    for proporcao, peso, valor, i in itens:
        if peso_total + peso <= W:
            peso_total += peso
            valor_total += valor

    return valor_total

# Função 2: Recursiva Pura (Ingênua / Força Bruta)

def knapsack_recursive(pesos, valores, W):
    """
    Resolve o problema da mochila 0/1 usando recursão pura (ingênua).
    Explora todas as combinações possíveis (força bruta).

    Parâmetros:
    pesos (list): Lista de pesos dos itens.
    valores (list): Lista de valores dos itens.
    W (int): Capacidade máxima da mochila.

    Retorno:
    int: O valor total ótimo.

    Complexidade Teórica:
    - O(2^N): Cada item tem duas escolhas (incluir/excluir),
              gerando uma árvore de recursão exponencial de altura N.
    - Ω(2^N): No pior caso, explora todas as ramificações.
    - Θ(2^N): Complexidade de tempo exponencial.
    """
    n = len(pesos)

    def _knapsack_rec(n_itens, W_restante):
        """
        Função auxiliar recursiva.
        n_itens: Número de itens considerados (do 0 ao n_itens-1)
        W_restante: Capacidade restante
        """
        
        # Caso base: Não há mais itens ou não há mais capacidade
        if n_itens == 0 or W_restante == 0:
            return 0

        # Índice do item atual (processando do fim para o começo)
        i = n_itens - 1

        # Caso 1: O item atual NÃO cabe na mochila
        if pesos[i] > W_restante:
            # Não podemos incluir o item, passamos para o próximo (n-1)
            return _knapsack_rec(n_itens - 1, W_restante)

        # Caso 2: O item cabe. Temos duas escolhas:
        
        # Escolha A: Incluir o item
        # (Valor do item) + (valor ótimo do restante da mochila)
        incluir = valores[i] + _knapsack_rec(n_itens - 1, W_restante - pesos[i])

        # Escolha B: Excluir o item
        # (Valor ótimo sem este item, com a mesma capacidade)
        excluir = _knapsack_rec(n_itens - 1, W_restante)

        # Retornamos o máximo das duas escolhas
        return max(incluir, excluir)

    # Inicia a recursão com todos os 'n' itens e capacidade total 'W'
    return _knapsack_rec(n, W)

# Função 3: Recursiva com Memoização (Top-Down)

def knapsack_memoization(pesos, valores, W):
    """
    Resolve o problema da mochila 0/1 usando recursão com memoização
    (Programação Dinâmica Top-Down).

    Armazena resultados de subproblemas (n_itens, W_restante)
    para evitar recálculos.

    Parâmetros:
    pesos (list): Lista de pesos dos itens.
    valores (list): Lista de valores dos itens.
    W (int): Capacidade máxima da mochila.

    Retorno:
    int: O valor total ótimo.

    Complexidade Teórica:
    - O(N * W): Número de subproblemas únicos é N * W.
    - Ω(N * W): No pior caso, precisamos calcular todos os estados.
    - Θ(N * W): Cada estado (n_itens, W_restante) é calculado apenas uma vez.
    """
    n = len(pesos)
    
    # Cache (memo) para armazenar resultados.
    # Usamos um dicionário para chaves (n, W).
    # Poderia ser uma matriz[n+1][W+1] inicializada com -1.
    memo = {}

    def _knapsack_memo(n_itens, W_restante):
        """Função auxiliar recursiva com memoização"""
        
        # Chave do estado atual
        estado = (n_itens, W_restante)

        # Se já calculamos este estado, retorna o valor do cache
        if estado in memo:
            return memo[estado]

        # --- Lógica idêntica à recursão pura ---
        if n_itens == 0 or W_restante == 0:
            return 0

        i = n_itens - 1

        if pesos[i] > W_restante:
            resultado = _knapsack_memo(n_itens - 1, W_restante)
        else:
            incluir = valores[i] + _knapsack_memo(n_itens - 1, W_restante - pesos[i])
            excluir = _knapsack_memo(n_itens - 1, W_restante)
            resultado = max(incluir, excluir)
        # --- Fim da lógica idêntica ---
        
        # Armazena o resultado no cache antes de retornar
        memo[estado] = resultado
        return resultado

    return _knapsack_memo(n, W)


# Função 4: Programação Dinâmica (Bottom-Up)

def knapsack_dp(pesos, valores, W):
    """
    Resolve o problema da mochila 0/1 usando Programação Dinâmica
    (iterativa, Bottom-Up).

    Constrói uma tabela (matriz) de soluções para todos os subproblemas,
    começando dos menores até o problema principal.

    Parâmetros:
    pesos (list): Lista de pesos dos itens.
    valores (list): Lista de valores dos itens.
    W (int): Capacidade máxima da mochila.

    Retorno:
    int: O valor total ótimo.

    Complexidade Teórica:
    - O(N * W): Precisamos preencher uma tabela de tamanho (N+1) * (W+1).
    - Ω(N * W): A tabela deve ser totalmente preenchida.
    - Θ(N * W): Complexidade de tempo e espaço (para a tabela).
    """
    n = len(pesos)
    
    # Criamos a tabela DP com n+1 linhas e W+1 colunas
    # dp[i][w] = valor máximo que podemos obter usando os
    #            *primeiros 'i' itens* com uma *capacidade máxima 'w'*.
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Loop principal (Bottom-Up)
    # i = número de itens considerados (de 1 até n)
    # (índice 0 da tabela é o caso base, 0 itens)
    for i in range(1, n + 1):
        # w = capacidade atual (de 1 até W)
        # (índice 0 da tabela é o caso base, capacidade 0)
        for w in range(1, W + 1):
            
            # Índices do item atual (listas são 0-indexadas)
            peso_item_atual = pesos[i-1]
            valor_item_atual = valores[i-1]

            # Caso 1: O item atual NÃO cabe na capacidade 'w'
            if peso_item_atual > w:
                # O valor ótimo é o mesmo que sem este item
                # (copia o valor da linha de cima)
                dp[i][w] = dp[i-1][w]
            else:
                # Caso 2: O item CABE. Temos duas escolhas:
                
                # Escolha A: Não incluir o item 'i'
                # (O valor é o mesmo da linha de cima)
                excluir = dp[i-1][w]
                
                # Escolha B: Incluir o item 'i'
                # (Valor do item) + (Valor ótimo da linha de cima
                # com a capacidade restante)
                incluir = valor_item_atual + dp[i-1][w - peso_item_atual]
                
                # A solução para dp[i][w] é o máximo das duas escolhas
                dp[i][w] = max(excluir, incluir)

    # O resultado final está na última célula da tabela
    # (valor ótimo usando TODOS os 'n' itens com capacidade 'W')
    return dp[n][W]




# Bloco de Testes

if __name__ == "__main__":
    
    print("--- Teste 1: Exemplo do Enunciado ---")
    pesos1 = [2, 3, 4, 1]
    valores1 = [10, 12, 20, 3]
    capacidade1 = 6
    # Item A(2,10), B(3,12), C(4,20), D(1,3)
    # Proporções: A=5, B=4, C=5, D=3
    # Solução Gulosa (A+C) = 6kg, 30 val (Neste caso, acerta)
    # Solução Ótima (A+C) = 6kg, 30 val

    print(f"Capacidade Máxima: {capacidade1} kg")
    print(f"Pesos: {pesos1}")
    print(f"Valores: {valores1}")
    print("-" * 30)

    val_g1 = knapsack_greedy(pesos1, valores1, capacidade1)
    print(f"[Gulosa] Valor: {val_g1}")

    val_r1 = knapsack_recursive(pesos1, valores1, capacidade1)
    print(f"[Recursiva Pura] Valor: {val_r1}")

    val_m1 = knapsack_memoization(pesos1, valores1, capacidade1)
    print(f"[Memoização] Valor: {val_m1}")

    val_d1 = knapsack_dp(pesos1, valores1, capacidade1)
    print(f"[PD Bottom-Up] Valor: {val_d1}")
    
    print(f"\nSolução Ótima Esperada: 30\n")
    assert val_r1 == 30
    assert val_m1 == 30
    assert val_d1 == 30

    print("=" * 40)

    print("\n--- Teste 2: Demonstração da FALHA Gulosa ---")
    # Caso clássico onde a estratégia gulosa por proporção falha.
    pesos2 = [10, 20, 30]
    valores2 = [60, 100, 120]
    capacidade2 = 50
    # Itens:
    # A: (10, 60) -> Proporção 6.0
    # B: (20, 100) -> Proporção 5.0
    # C: (30, 120) -> Proporção 4.0
    
    # Solução Gulosa:
    # 1. Pega A (val=60, peso=10). Resta W=40.
    # 2. Pega B (val=100, peso=20). Resta W=20.
    # 3. Não pode pegar C.
    # Total Guloso: 160 (Itens A+B)
    
    # Solução Ótima:
    # 1. Pega B (val=100, peso=20).
    # 2. Pega C (val=120, peso=30).
    # Total: 220 (Itens B+C), Peso = 50.
    
    print(f"Capacidade Máxima: {capacidade2} kg")
    print(f"Pesos: {pesos2}")
    print(f"Valores: {valores2}")
    print("-" * 30)

    val_g2 = knapsack_greedy(pesos2, valores2, capacidade2)
    print(f"[Gulosa] Valor: {val_g2}  <-- NÃO-ÓTIMO!")

    val_r2 = knapsack_recursive(pesos2, valores2, capacidade2)
    print(f"[Recursiva Pura] Valor: {val_r2}")

    val_m2 = knapsack_memoization(pesos2, valores2, capacidade2)
    print(f"[Memoização] Valor: {val_m2}")

    val_d2 = knapsack_dp(pesos2, valores2, capacidade2)
    print(f"[PD Bottom-Up] Valor: {val_d2}")

    print(f"\nSolução Ótima Esperada: 220\n")
    assert val_g2 == 160
    assert val_r2 == 220
    assert val_m2 == 220
    assert val_d2 == 220