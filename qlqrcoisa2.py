'''
def separar_campos(linha):
    lista = []
    palavra = ''
    i = 0
    while i < len(linha):
        if linha[i] == '"':
            i += 1
            while linha[i] != '"':
                palavra += linha[i]
                i += 1
            lista.append(palavra)
            palavra = ''
            i+=1
        if linha[i] == ';':
            lista.append(palavra)
            palavra = ''
            i+=1
        else:
            palavra += linha[i]
            i+=1
    return(lista)

print(separar_campos('Ana;"azul;verde";biel;fim'))
print(separar_campos(';'))
'''

'''
def separar_campos(linha):
    lista2 = []
    palavra = ''
    dentro = False
    lista1 = linha.split(';')
    for i in lista1:
        if dentro == False:
            if '"' in i:
                dentro = True
                palavra = ''
                for i2 in i: 
                    if i2 != '"':
                       palavra += i2
            else:
                lista2.append(i)
        else:
            palavra += ';'
            for i2 in i: 
                if i2 != '"':
                    palavra += i2
            if '"' in i:
                dentro = False
                lista2.append(palavra)
    return(lista2)
'''
'''
def separar_campos(linha):
    lista2 = []
    palavra = ''
    dentro = False
    lista1 = linha.split(';')
    for i in lista1:
        for i2 in i:
            if i2 == '"' and dentro == False:
                #abriu aspas
                dentro = True
                palavra = ''
            elif i2 == '"' and dentro == True:
                #fecha aspas
                lista2.append(palavra)
                dentro = False
            elif dentro == True:
                #já está dentro das aspas
                palavra += i2
        if dentro == False:
            lista2.append(i)
    return(lista2)
'''
def separar_campos(linha):
    lista1 = []
    palavra = ''
    dentro = False
    for i in linha:
        if i == ';' and dentro == False:
            lista1.append(palavra)
            palavra = ''
        elif i == '"' and dentro == False:
            #abre aspas
            dentro = True
        elif i == '"' and dentro == True:
            #fecha aspas"
            dentro = False
        else: 
            palavra += i
    lista1.append(palavra)
    return(lista1)


print(separar_campos('"Ana";"azul;verde";"fim"'))
