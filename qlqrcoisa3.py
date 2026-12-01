tempoB = int(input())
tempoP = int(input())
if tempoR > tempoP:
    trava = True
else:
    trava = False
def contagem(tempoB):
    #casos base
    if tempoB == 1 and trava == True:
        print('Bomba desativada automaticamente!')
        tempoR = tempoB-1
        return tempoB-1
    elif tempoR == 1 and trava == False:s
        print('Seja rápido. Falta 1 segundo')
        f = [0, 1]
        return ???
    elif tempoR == 0:
        print('Cabum!!!! Explodiu')
        return ???
    #recursão
    else:
        tempoR = fibonacci( tempoR - 1)
        print(f[n-1], end = ' ')
        return tempoR + 1
        
fibonacci(8)
