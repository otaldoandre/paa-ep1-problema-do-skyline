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
   skyline = 2T(n/2) + O(n) + O(1)

   Pelo Teorema do Mestre caso 2 temos que f(n) = Θ(n^log_b(a) * log^(k+1)(n)) = Θ(n * log(n))
   Para o corrente problema, temos que a = 2, b = 2 e k = 0, logo f(n) = Θ(n * log(n))
   5.2 Espaço (pilha de recursão e estruturas auxiliares)

6. Testes (como executar e o que cada caso verifica)

7. Uso de ferramentas de IA
