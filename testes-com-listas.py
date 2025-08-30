def teste_append(): # Teste com: "lista".append() - Adiciona um elemento no final de uma lista
    x = [1, 2, 3]
    x.append('x')

    print(x)

    # Saída:
    # [1, 2, 3, 'x']

def teste_clear(): # Teste com: "lista".clear() - Remove todos os itens da lista
    x = [1, 2, 3, 'x']
    print(x)

    x.clear()
    print(x)

    # Saída:
    # [1, 2, 3]
    # [] 

def teste_copy_e_list(): # Teste com: "lista".copy() e list("lista") - Armazenam uma duplicata de uma lista em uma variável (Serve para fazer a copia de uma lista sem interagir com a original, somente com a duplicata)
    x = [1, 2, 3]

    y = x.copy()
    y.append('teste')

    z = list(x)
    z.append('teste_2')

    print(x)
    print(y)
    print(z)

    # Saída:
    # [1, 2, 3]
    # [1, 2, 3, 'teste']
    # [1, 2, 3, 'teste_2']

def teste_count(): # Teste com: "lista".count() - Conta o número de ocorrências de um elemento em uma lista
    x = [1, 2, 3, 2]
    print(x.count(2))

    # Saída:
    # 2

def teste_extend(): # Teste com: "lista".extend() - Funciona "extendendo" uma lista, adicionando os itens de uma "sub-lista" dentro da lista
    x = [1, 2, 3]
    x.extend([4,5,6])

    print(x)

    # Saída:
    # [1, 2, 3, 4, 5, 6]

def teste_index(): # Teste com: "lista".index() - Retorna a posição de um item em uma lista (A partir de 0!)
    x = [1, 2, 3]

    print(x.index(1))
    
    # Saída:
    # 0

def teste_insert(): # Teste com: "lista".insert("item", "posição (A partir de 0!)") - Insere um item em uma lista em uma posição específica
    x = [1, 2, 3]
    x.insert(0, 4)

    print(x)

    # Saída:
    # [4, 1, 2, 3]

def teste_pop(): # Teste com: "lista".pop() - Remove um item de uma lista em uma posição específica e retorna esse item. Se nenhum índice for especificado, ele remove e retorna o último item da lista.
    x = [1, 2, 3]
    print(x)

    print(x.pop(0))
    print(x)

    # Saída:
    # [1, 2, 3]
    # 1
    # [2, 3]

def teste_remove(): # Teste com: "lista".remove("item") - Remove a primeira ocorrência de um item específico na lista.
    x = [1, 2, 3]
    x.remove(3)
    print(x)

    # Saída:
    # [1, 2]

def teste_reverse(): # Teste com: reverse() - Reverte a lista.
    x = [1, 2, 3]
    x.reverse()
    print(x)

    # Saída:
    # [3, 2, 1]

def teste_sort(): # Teste com: sort() - Organiza a lista de forma crescente e decrescente.
    x = [3, 1, 4, 5, 2]
    x.sort()

    print(x)

    # Saída:
    # [1, 2, 3, 4, 5]

    # Organizar de forma decrescente:

    x.sort(reverse=True)
    print(x)

    # Saída:
    # [5, 4, 3, 2, 1]