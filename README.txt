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

   Pseudocódigo

   silhuetaEdificio (edificio)
       se tamanho(edifício) = 0 então
           retorne (0,0)
       retorne [(edifício.e, edifício.h), (edifício.d, 0)]

   unirSilhuetas(s1, s2)
       i, j = 0;
       tam_1 = tamanho(s1)
       tam_2 = tamanho(s2)
       s3 = []

       h1_ativa = 0
       h2_ativa = 0
       h3 = 0  # ultima altura adicionada em s3

       enquanto i < tam_1 e j < tam_2:
           x1, y1 = int(s1[i, 0]), int(s1[i, 1])
           x2, y2 = int(s2[j, 0]), int(s2[j, 1])

           se x1 < x2 então:
               x = x1
               h1_ativa = y1
               i += 1
           senão se x2 < x1 então:
               x = x2
               h2_ativa = y2
               j += 1
           se não:
               # empate, atualiza ambas as alturas ativas antes de decidir
               x = x1
               h1_ativa = y1
               h2_ativa = y2
               i += 1
               j += 1

           max_h = max(h1_ativa, h2_ativa)
           se max_h != h3 então:
               s3.append([x, max_h])
               h3 = max_h

       # descarrega o restante de s1 sem repetir alturas
       enquanto i < tam_1:
           x1, y1 = int(s1[i, 0]), int(s1[i, 1])
           if y1 != h3:
               s3.append([x1, y1])
               h3 = y1
           i += 1

       # descarrega o restante de s2 sem repetir alturas
       enquanto j < tam_2:
           x2, y2 = int(s2[j, 0]), int(s2[j, 1])
           if y2 != h3:
               s3.append([x2, y2])
               h3 = y2
           j += 1

       se !s3:
           retorne []
       retorne s3

   skyline(e, i, j): #(edificios, inicio, fim)
       se i = j então:
           retorne silhuetaEdificio(e[i])
       se i > j então: #silhueta vazia
           retorne []
       meio = (i+j)//2
       esq = skyline(e, i, meio)
       dir = skyline(e, meio+1, j)
       uniao = unirSilhuetas(esq,dir)
       retorne uniao

   4.1 Casos básicos
   4.2 Divisão
   4.3 Chamadas recursivas
   4.4 União e justificativa da correção

5. Análise de complexidade
   5.1 Recorrência e tempo
   silhuetaEdificios = O(1)
   unirSilhuetas = O(tam1 + tam2) = O(n)
   Algoritmo mergesort = O(n * log(n))
   skyline:
   T(1) = Θ(1)
   T(n) = 2T(n/2) + O(n)


   Pelo Teorema do Mestre caso 2 temos que se f(n) = Θ(n^log_b(a)) então T(n) = Θ(n^log_b(a) * log(n))
   Para o corrente problema, temos que a = 2, b = 2 e f(n) = n, ou seja, f(n) = Θ(n^log_2(2)) = Θ(n^1) = Θ(n).
   Logo, T(n) = Θ(n * log(n))

   Sendo assim, somando a complexidade do algoritmo de ordenação com a complexidade do algoritmo do skyline, temos que a complexidade final do algoritmo é O(n * log(n)) + O(n * log(n)) = O(n * log(n))
   5.2 Espaço (pilha de recursão e estruturas auxiliares)
   A complexidade da pilha de recursão se dá pela quantidade de chamadas recursivas do algoritmo mergesort e skyline. Como as duas funções possuem a mesma altura na árvore de recursão (pois, são dois algoritmos de divisão e conquista), temos que a altura da árvore de recursão é log(n), visto que a cada chamada recursiva o tamanho do problema é divido em duas partes. Logo, a complexidade da pilha de recursão é O(log(n)).
   Para as estruturas auxiliares, temos:
   silhuetaEdificios: retorna uma lista com 2 pares, logo a complexidade é O(1).
   unirSilhuetas: cria uma lista de tamanho n, logo a complexidade é O(n).
   mergesort: cria uma lista de tamanho n, logo a complexidade é O(n).
   skyline: cria uma lista de tamanho n, logo a complexidade é O(n).

   Logo, a complexidade final do espaço utilizado pelo algoritmo é dada por O(log(n)) + O(n) + O(n) + O(n) + O(n) = O(n).

6. Testes (como executar e o que cada caso verifica)

7. Uso de ferramentas de IA
