n = int(input())
t = int(input())
TotalR = 0
Mnum = 0
ListaP = []

def inteirador_listas(lista):
    lista2 = []
    for i in lista:
        lista2.append(int(i))
    return(lista2)

for i in range(n):
    lista = input().split(' ')
    lista = inteirador_listas(lista)
    ListaP.append(lista)

listaP2 = []

def Total_lista(lista):
    ttl = 0
    for i in lista:
        ttl += i
    return(ttl)

for microlista in ListaP:
    if microlista[t] > Mnum:
        #esta é a condição para add ao final
        Mnum = microlista[t]
        listaP2.append(i)
    elif microlista[t] <= Mnum:
        for i2 in range(len(listaP2)):
            #verificando se existe um 'microlista[t]' igual
            microlista2 = listaP2[i2]
            if microlista2[t] == microlista[t]:
                if Total_lista(microlista2) < Total_lista(microlista):
                 #se o total da nova for maior, ela deve vir depois
                    listaP2.insert((i2+1), microlista)
                else:
                    listaP2.insert(i2, microlista)
            elif microlista[t] > listaP2[i2-1][t] and microlista[t] < listaP2[i2][t]:
            #se a microlista atual estiver entre a microlista2 e sua antecessora, 
            # ela deve ser adicionada no local
                listaP2.insert(i2, microlista)
print(listaP2)




