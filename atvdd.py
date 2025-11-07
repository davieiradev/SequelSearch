def pesquisa_sequencial(lista, valor_procurado):
    for i in range(len(lista)):
        if lista[i] == valor_procurado:
            return i
    return -1

lista = [3, 5, 7, 9, 11, 13, 15]

valor = 9

indice = pesquisa_sequencial(lista, valor)

if indice != -1:
    print(f"Valor {valor} encontrado na posição {indice}.")
else:
    print(f"Valor {valor} não encontrado na lista.")







