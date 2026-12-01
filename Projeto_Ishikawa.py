'''
Vamos fazer um corretor de códigos python, no python. 
Será uma função, que chama a função escrita pelo usuário.
Ela utilizará 6 inputs (determinados por questão) e comparará 
com 6 outputs, e se eles estão de acordo com o esperado.


'''
banco = {
    questao1 : ((1,2),(45,3),(3),(48))
    questao2 : ('Hello World', '!@#$#@','Hello World!','!@#$#@!')
}
def correçao():
    if usuário(questao1[1]) == questao1[2]:
        print('correto')
    else:
        print('incorreto')
    return

def usuário(a,b):
    return(a+b)



correçao()