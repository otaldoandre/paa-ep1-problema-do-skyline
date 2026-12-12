Projeto e Análise de Algoritmos - EP1: Problema do Skyline

Integrantes:
    - André Alves Paula da Costa - 834681
    - Rick Robert Tomaz Rezende - 831595
    - Vinicius Souza Rodrigues - 833212

Vídeo: <link>

1. Requisitos e instalação
É necessário a versão de Python 3.15.2 para rodar a aplicação. Além disso, as seguintes bibliotecas de Python devem estar instaladas:
- numpy 
- matplotlib


2. Execução

Para executar a aplicação é necessário especificar uma entrada em um arquivo 'entrada.txt' onde o mesmo possui um edifício (s) representados de acordo com a representação apresentada no enunciado do trabalho. 

python skyline.py entrada.txt saida.txt [imagem.svg]

O comando '[imagem.svg]' é opcional.
3. Estrutura dos arquivos

skyline.py   -> arquivo principal: lê a entrada, contém as funções
                   silhuetaEdificio, unirSilhuetas e skyline, grava a
                   saída e gera a imagem SVG.
   README.txt   -> este arquivo.
   testes/      -> casos de teste: testeXX_in.txt (entrada) e
                   testeXX_out.txt (saída esperada).
   input.txt, output.txt, imagem.svg -> exemplo de entrada, saída e
                   imagem gerados pelo programa.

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
        Para a silhueta de nenhum edifício retorna um skyline vazio.
        Para a silhueta de um único edifício retorna a silhueta daquele edifício.
        se i = j então:
           retorne silhuetaEdificio(e[i])
        se i > j então: #silhueta vazia
            retorne []
   4.2 Divisão
        Com a lista de edifícios organizada por "e" é separado em metade dos edifícios que tem os menores valores de "e" e metade com os maiores. Com diferença de no máximo 1 em quantidade de edifícios.
        meio = (i+j)//2
        onde i e j são o inicio e o fim daquela seção da lista de edifícios.
   4.3 Chamadas recursivas
        Baseadas na divisão, as chamadas recursivas são para o lado esquerdo (edifícios de i até meio) e para o lado direito (edifícios de meio+1 até j).
        esq = skyline(e, i, meio)
        dir = skyline(e, meio+1, j)
        Como do lado esquerdo o j diminui e do lado direito o i cresce, eventualmente i > j ou i = j, fazendo com que a recursão sempre chegue em um caso base retornando algum valor.
   4.4 União e justificativa da correção
       A união das sub-silhuetas esquerda (esq) e direita (dir) é feita pela chamada uniao = unirSilhuetas(esq, dir). A função recebe duas matrizes validas e monta a silhueta final na lista auxiliar s3 (que depois vira um array), usando dois indices de leitura (i para s1 e j para s2) e tres variaveis que começam em 0: h1_ativa (altura atual de s1), h2_ativa (altura atual de s2) e h3 (última altura gravada em s3).

        O algoritmo funciona corretamente para qualquer quantidade n de edifícios, abaixo a corretude por indução:
	- Parâmetro da indução: o número n de edifícios do intervalo.
        - Casos base (n = 0 e n = 1):
          Quando i > j (entrada vazia, n = 0), skyline devolve uma matriz vazia. Quando i == j (n = 1), silhuetaEdificio(e[i]) transforma o edificio [e, h, d] na matriz [[e, h], [d, 0]]. Como e < d e h > 0, os pontos ficam em ordem crescente de x, sem repetir alturas seguidas e terminando no chão (altura 0).
        - Hipótese de indução: suponha que o skyline está correto para qualquer intervalo com menos de n edifícios. Então esq e dir são as silhuetas corretas das metades.
	- Passo recursivo e garantia da união (n >= 2):
          Como esq (s1) e dir (s2) já representam corretamente as silhuetas das metades esquerda e direita (ordenadas por x e sem pontos repetidos), cada passo de unirSilhuetas(s1, s2) mantém quatro regras:
          1. Ordem crescente de x: a cada rodada do laço principal (enquanto i < tam_1 e j < tam_2), o código compara x1 = s1[i, 0] com x2 = s2[j, 0] e escolhe o menor x, avançando apenas o índice correspondente (ou os dois juntos, se x1 == x2). Isso garante que s3 seja montada sempre da esquerda para a direita.
          2. Empate na mesma posição (x1 == x2): quando s1 e s2 tem um ponto no mesmo valor de x, as duas alturas ativas (h1_ativa = y1 e h2_ativa = y2) são atualizadas antes de calcular max_h. Isso evita gravar o mesmo x duas vezes e resolve corretamente edifícios encostados ou que começam e terminam no mesmo lugar.
          3. Escolha do ponto mais alto visível: em cada posição x analisada, a altura que aparece por cima é sempre a maior entre as duas metades ativas, dada por max_h = max(h1_ativa, h2_ativa). Assim, quando o edifício mais alto de um lado acaba, a silhueta desce para o topo do edifício que ainda estiver ativo do outro lado (ou vai para 0, se não sobrar nenhum).
          4. Sem pontos seguidos de mesma altura: um novo par [x, max_h] só entra em s3 quando max_h != h3. Essa mesma checagem (y1 != h3 e y2 != h3) também é feita nos dois laços finais que descarregam o que sobrou de s1 ou s2. Com isso, edifícios escondidos atras de outros ou encostados na mesma altura se juntam em uma linha só, sem repetir alturas.
	Término do laço: cada rodada avança i, j ou os dois, então o laço termina em no máximo tam_1 + tam_2 rodadas. Quando uma lista acaba, sua altura atual é 0, porque toda silhueta termina no chão. Por isso o máximo é a altura da outra lista, e copiar o restante sem repetir alturas está correto.

	Portanto, o algoritmo está correto.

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
    Os casos de teste estão organizados na pasta "testes/", compostos por pares de arquivos de entrada ("testeXX_in.txt") e suas saídas esperadas ("testeXX_out.txt").
    6.1 Como executar os testes

   Para executar um caso de teste individualmente (gerando a saída e opcionalmente o arquivo de imagem):
       python skyline.py testes/teste01_in.txt saida01.txt imagem01.svg

   Para comparar o arquivo gerado com o gabarito esperado:
   - No Windows (PowerShell):
       fc.exe /W saida01.txt testes\teste01_out.txt

   Para executar e validar todos os 11 casos de teste em lote no PowerShell:
       1..11 | ForEach-Object {
           $num = "{0:D2}" -f $_
           python skyline.py "testes/teste${num}_in.txt" "testes/saida${num}.txt"
           fc.exe /W "testes\saida${num}.txt" "testes\teste${num}_out.txt"
       }

   6.2 Descrição do que cada caso de teste verifica

   - Teste 01 (teste01_in.txt / teste01_out.txt):
     Caso de referencia do enunciado, com 7 edifícios fora de ordem. Verifica o funcionamento geral do algoritmo combinando sobreposições parciais, edificio totalmente encoberto e intervalos vazios entre blocos.

   - Teste 02 (teste02_in.txt / teste02_out.txt):
     Entrada vazia. Verifica o caso base, garantindo que a saída contenha apenas "0" e que a geração da imagem desenhe apenas a linha de base horizontal sem erros de indexação.

   - Teste 03 (teste03_in.txt / teste03_out.txt):
     Um único edifício. Verifica o caso base unitário da função silhuetaEdificio, garantindo a geração exata dos dois pontos críticos.

   - Teste 04 (teste04_in.txt / teste04_out.txt):
     Edifícios separados por espaços vazios. Verifica se o contorno retorna corretamente a altura 0 ao termino de cada edifícios antes de iniciar o proximo bloco.

   - Teste 05 (teste05_in.txt / teste05_out.txt):
     Sobreposição parcial formando degraus de subida e descida. Verifica se, ao termino de um edifícios mais alto, a silhueta desce corretamente para a altura de um edifício intermediário ainda ativo, em vez de cair diretamente para 0.

   - Teste 06 (teste06_in.txt / teste06_out.txt):
     Edifícios inteiramente contidos dentro de um edifícios maior (mesmo inicio/fim ou internos). Verifica se os pontos internos encobertos são ignorados e se não ha quedas duplicadas para 0 no descarregamento final da união.

   - Teste 07 (teste07_in.txt / teste07_out.txt):
     Edifícios sobrepostos de mesma altura. Verifica a eliminação de pontos redundantes, fundindo os edifícios em um único teto continuo sem repetir alturas consecutivas.

   - Teste 08 (teste08_in.txt / teste08_out.txt):
     Empate de coordenadas horizontais no inicio ou no termino de múltiplos edifícios. Verifica se ambas as alturas ativas são atualizadas simultaneamente antes de registrar o máximo, mantendo as coordenadas x estritamente crescentes.

   - Teste 09 (teste09_in.txt / teste09_out.txt):
     Edifícios adjacentes, tanto de mesma altura quanto de alturas distintas. Verifica a fusão continua sem passagem indevida pelo nível 0 no ponto de encontro.

   - Teste 10 (teste10_in.txt / teste10_out.txt):
     Edifícios duplicados (entradas idênticas). Verifica a união, garantindo que triplas repetidas não gerem pontos duplicados na silhueta final.

   - Teste 11 (teste11_in.txt / teste11_out.txt):
     Entrada fornecida em ordem inversa, utilizando os mesmos edifícios do Teste 05. Verifica a invariância do resultado em relação a ordem de entrada e o correto funcionamento da pré ordenação com mergesort.

7. Uso de ferramentas de IA
    - Identificação de erro no caso base vazio (n = 0): o retorno de um vetor vazio causava falha de indexação na etapa de união das silhuetas e erro de acesso (IndexError) na geração do gráfico.
    - Correção do cabeçalho do arquivo de saída: a primeira linha gravada estava registrando o numero de edificios da entrada em vez da quantidade de pares críticos da silhueta resultante, ajustando o arquivo ao formato especificado no enunciado.
   - Apoio na revisão e cobertura dos casos de teste: verificação das saídas esperadas elaboradas e na conferencia de que os cenários de entrada cobriam todos os casos exigidos (entrada vazia, edifício único, edifícios disjuntos, sobreposições parciais, edifícios encobertos, mesmas alturas, empates de coordenadas, adjacências, duplicatas e entradas fora de ordem).
