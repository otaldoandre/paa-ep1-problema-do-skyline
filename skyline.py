"""
Projeto e Análise de Algoritmos - EP1: Problema do Skyline

Integrantes:
    - André Alves Paula da Costa - 834681
    - Rick Robert Tomaz Rezende (RA 831595)
    - Vinicius Souza Rodrigues RA 833212

"""

import sys
import numpy as np
from arquivos import ler_edificios, escrever_silhueta
from imagem_svg import gerar_svg
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

def silhuetaEdificio(edificio:np.ndarray): #edificio = np.array([e,h,d])
    e = edificio
    if e.size == 0:
        return np.array([0,0],dtype=int)
    return np.array([[e[0], e[1]],[e[2],0]],dtype=int)


def unirSilhuetas(s1: np.ndarray, s2: np.ndarray):
    i = j = 0
    tam_1 = len(s1)
    tam_2 = len(s2)
    s3 = []
    
    h1_ativa = 0
    h2_ativa = 0
    h3 = 0  # ultima altura adicionada em s3

    while i < tam_1 and j < tam_2:
        x1, y1 = int(s1[i, 0]), int(s1[i, 1])
        x2, y2 = int(s2[j, 0]), int(s2[j, 1])

        if x1 < x2:
            x = x1
            h1_ativa = y1
            i += 1
        elif x2 < x1:
            x = x2
            h2_ativa = y2
            j += 1
        else:
            # empate, atualiza ambas as alturas ativas antes de decidir
            x = x1
            h1_ativa = y1
            h2_ativa = y2
            i += 1
            j += 1

        max_h = max(h1_ativa, h2_ativa)
        if max_h != h3:
            s3.append([x, max_h])
            h3 = max_h

    # descarrega o restante de s1 sem repetir alturas
    while i < tam_1:
        x1, y1 = int(s1[i, 0]), int(s1[i, 1])
        if y1 != h3:
            s3.append([x1, y1])
            h3 = y1
        i += 1

    # descarrega o restante de s2 sem repetir alturas
    while j < tam_2:
        x2, y2 = int(s2[j, 0]), int(s2[j, 1])
        if y2 != h3:
            s3.append([x2, y2])
            h3 = y2
        j += 1

    if not s3:
        return np.empty((0, 2), dtype=int)
    return np.array(s3, dtype=int)
            


def skyline(e, i, j): #(edificios, inicio, fim)
    if i == j:
        return silhuetaEdificio(e[i])
    if i > j: #silhueta vazia
        return np.empty((0, 2), dtype=int)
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

file_out = open(file_out_name, "w", encoding="utf-8")
file_out.write(str(len(sky)))
file_out.write('\n')
for dot in sky:
    s = ''
    for i in range(0,2):
        s = s+' '*i+str(dot[i])
    s = s+'\n'
    file_out.write(s)
file_out.close()

if len(args) == 3:
    if len(sky) == 0:
        plt.axhline(0, color="black", linewidth=2)
        plt.xlim(0, 10)
        plt.ylim(0, 5)
    else:
        x = [sky[0][0]] + [point[0] for point in sky]
        h = [0] + [point[1] for point in sky]
        ax = plt.gca()

        ax.set_xticks(x)
        ax.set_yticks(sorted(set(h)))

        plt.fill_between(x, h, step="post", color="#b0b0b0", alpha=0.8)
        plt.step(x, h, where="post", color="black")

    plt.xlabel("x")
    plt.ylabel("Height")
    plt.title("Skyline")
    plt.grid()
    plt.savefig(args[2], format="svg", bbox_inches="tight")
    

    
    
    


