Projeto e Análise de Algoritmos - EP1: Problema do Skyline

Integrantes:
    - André Alves Paula da Costa - 834681
    - Nome Completo (RA 000000)
    - Nome Completo (RA 000000)

Vídeo: <link>

1. Requisitos e instalação

2. Execução

3. Estrutura dos arquivos

4. Solução por Divisão e Conquista
   4.1 Casos básicos
   4.2 Divisão
   4.3 Chamadas recursivas
   4.4 União e justificativa da correção

5. Análise de complexidade
   5.1 Recorrência e tempo
   silhuetaEdificios = O(1)
   unirSilhuetas = O(tam1 + tam2) = O(n)
   Algoritmo mergesort = O(n * log(n))
   skyline = 2T(n/2) + O(n) + O(1)


   Pelo Teorema do Mestre caso 2 temos que f(n) = Θ(n^log_b(a) * log^(k+1)(n)) = Θ(n * log(n))
   Para o corrente problema, temos que a = 2, b = 2 e k = 0, logo f(n) = Θ(n * log(n))

   Sendo assim, somando a complexidade do algoritmo de ordenação com a complexidade do algoritmo do skyline, temos que a complexidade final do algoritmo é O(n * log(n)) + O(n * log(n)) = O(n * log(n))
   5.2 Espaço (pilha de recursão e estruturas auxiliares)
   A complexidade da pilha de recursão se dá pela quantidade de chamadas recursivas do algoritmo mergesort e skyline. Como as duas funções possuem a mesma altura na árvore de recursão (pois, são dois algoritmos de divisão e conquista), temos que a altura da árvore de recursão é log(n), visto que a cada chamada recursiva o tamanho do problema é divido em duas partes. Logo, a complexidade da pilha de recursão é O(log(n)).
   Para as estruturas auxiliares, temos:
   silhuetaEdificios: cria uma lista de tamanho n, logo a complexidade é O(n).
   unirSilhuetas: cria uma lista de tamanho n, logo a complexidade é O(n).
   mergesort: cria uma lista de tamanho n, logo a complexidade é O(n).
   skyline cria uma lista de tamanho n, logo a complexidade é O(n).

   Logo, a complexidade final do espaço utilizado pelo algoritmo é dada por O(log(n)) + O(n) + O(n) + O(n) + O(n) = O(n).

6. Testes (como executar e o que cada caso verifica)

7. Uso de ferramentas de IA
