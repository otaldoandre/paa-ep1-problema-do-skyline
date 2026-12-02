"""
Projeto e Análise de Algoritmos - EP1: Problema do Skyline

Integrantes:
    - André Alves Paula da Costa - 834681
    - Nome Completo (RA 000000)
    - Nome Completo (RA 000000)

"""

import sys
import numpy as np
from arquivos import ler_edificios, escrever_silhueta
from imagem_svg import gerar_svg


def silhuetaEdificio(edificio:np.ndarray): #edificio = np.array([e,h,d])
    e = edificio
    if e.size == 0:
        return np.array([0,0],dtype=int)
    return np.array([[e[0], e[1]],[e[2],0]],dtype=int)


def unirSilhuetas(s1:np.ndarray, s2:np.ndarray):
    """

    Une duas silhuetas em uma só, tomando em cada posição a maior das duas
    alturas.

    Parâmetros:
        s1 -> silhueta: lista de pares (x, h), com x estritamente crescente
        s2 -> silhueta no mesmo formato de s1

    Retorno:
        Silhueta da união, no mesmo formato.

    ----

    Convenções da silhueta (Seção 1 do enunciado do EP1):
        - x estritamente crescente;
        - sem dois pares consecutivos com a mesma altura;
        - intervalos sem edifícios aparecem com altura 0;
        - começa com altura positiva e termina com altura 0.

    Se s1 e s2 mudam de altura no mesmo x, as duas mudanças são
    consideradas antes de registrar a altura resultante.

    Complexidade: O(p + q), sendo p e q os números de pares de s1 e s2.

    """
    i = j = 0
    tam_1 = s1.size/2 #cada elemento de silhueta é no formato [x, h], então a quantidade de elementos [x,h] é metade do size
    tam_2 = s2.size/2
    s3 = np.empty((1,2),dtype=int)
    tx = 0
    h3 = -1
    x = -1
    while(i < tam_1 or j<tam_2):
        if i >= tam_1:
            s3 = np.vstack((s3, s2[j]))
            j += 1
            continue
        if j >= tam_2:
            s3 = np.vstack((s3, s1[i]))
            i+=1
            continue
        x1 = s1[i,0]
        x2 = s2[j,0]
        h1 = s1[i,1]
        h2 = s2[j,1]
        #print('x1: ', x1,'\n h1: ', h1,'\n x2: ', x2,'\n h2: ', h2)
        #print('h3: ',h3,'\n')
        if x1 == x2:
            max_h = max(h1,h2)
            s3 = np.vstack((s3,np.array([x1,max_h],dtype=int)))
            i+=1
            j+=1
            continue
        last_stk = tx #ultima pilha
        if x1 < x2:
            x = x1
            tx = 1
            hx = h1
        else:
            x = x2
            tx = 2
            hx = h2
        #print('tx: ',tx,' | last_tx: ',last_stk,'\n')
        if hx > h3: #adiciona o ponto independente de qual silhueta
            s3 = np.vstack((s3,np.array([x,hx],dtype = int)))
            if tx == 1:
                i+=1
            else:
                j+=1
            h3=hx
            continue
        if hx == h3: #ignora o ponto
            if tx == 1:
                i+=1
            else:
                j+=1
            continue
        if  hx < h3: 
            if tx == last_stk: #adiciona o ponto se for da silhueta anterior
                s3 = np.vstack((s3,np.array([x,hx],dtype=int)))
                h3 = hx
                if tx == 1:
                    i+=1
                else:
                    j+=1
            else:
                if tx == 1:
                    i+=1
                else:
                    j+=1
                tx = last_stk
            #avança na lista de silhueta respectiva independente se adicionado ou não
    return s3[1:]
            


def skyline(e, i, j): #(edificios, inicio, fim)
    if i == j:
        return silhuetaEdificio(e[i])
    if i > j: #silhueta vazia
        return np.array([])
    meio = (i+j)//2
    esq = skyline(e, i, meio)
    dir = skyline(e, meio+1,j)
    uniao = unirSilhuetas(esq,dir)
    #print('união:\n',uniao)
    return uniao

    
args = sys.argv[1:]
file_in = open(args[0])
file_out_name = args[1]

i = 0
n = 0
edificios = np.empty((1,3),dtype=int)
for line in file_in:
    #print(line)
    if i == 0:
        n = int(line)
        if n == 0:
            break
        i+=1
        continue
    l_list = line.split()
    edificios = np.vstack((edificios,np.array([int(l_list[0]),int(l_list[1]),int(l_list[2])],dtype=int))) #append e,h,d

file_in.close()

edificios = edificios[1:]
edificios = edificios[np.argsort(edificios[:, 0], kind = "mergesort")]

sky = skyline(edificios, 0, n-1)

file_out = open(file_out_name, 'w')
file_out.write(str(n))
file_out.write('\n')
for dot in sky:
    s = ''
    for i in range(0,2):
        s = s+' '*i+str(dot[i])
    s = s+'\n'
    file_out.write(s)
file_out.close()

    
    
    


