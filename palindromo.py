def inverter(metade):
    inverso = ''
    for i in range(len(metade)):
        inverso += metade[-(i+1)]
    return(inverso)

def metades(mod):
    metade1 = ''
    metade2 = ''
    for i in range(int((tmn-mod)/2)):
        metade1 += palavra[i]
    #---------    
    for i in range(int(tmn/2)):
        metade2 += palavra[i+mod+int((tmn/2))]
    return (metade1,metade2)

def comparar(metade1,metade2, mod):
    pnts = 0
    for i in range(len(metade1)):
        if metade1[i] != metade2[i]:
            pnts += 1
        if pnts > 1:
            break
    if mod == 0:
        if pnts == 1:
            msg = 'ON'
        else: 
            msg = 'OFF'
    else: 
        if pnts > 1:
            msg = 'OFF'
        else:
            msg = 'ON'
    return (msg)

palavra = input()
tmn = len(palavra)
if tmn%2 == 0:
    paroimpar = 0
else:
    paroimpar = 1
metade1, metade2 = metades(paroimpar)
met1_inv = inverter(metade1)
final = comparar(met1_inv, metade2, paroimpar)
print(final)
