"""API FastAPI para conferir respostas das questões do Projeto_Ishikawa.

Execute com: uvicorn api_ishikawa:app --reload
"""

import subprocess

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from os_command import executar_codigo

app = FastAPI(
    title="Corretor de códigos - Projeto Ishikawa",
    description="Executa o código enviado pelo aluno e compara a saída com os resultados esperados.",
    version="1.0.0",
)

class Resposta(BaseModel):
    questao: int
    codigo: str


@app.get("/")
def inicio():
    return {"mensagem": "Corretor do Projeto Ishikawa", "documentacao": "/docs"}


def obter_dados_questao(numero: int):
    """Localiza a questão aceitando chaves inteiras ou strings no banco."""
    return banco.get(numero, banco.get(str(numero)))


@app.get("/questoes")
def listar_questoes():
    """Lista os casos de teste disponíveis para orientar a implementação."""
    return {
        numero: {"testes": dados[0], "enunciado": dados[2]}
        for numero, dados in banco.items()
    }


@app.get("/questoes/{numero}")
def obter_questao(numero: int):
    """Retorna uma questão escolhida pelo número, como GET /questoes/1."""
    questao = obter_dados_questao(numero)
    if questao is None:
        raise HTTPException(status_code=404, detail="Questão não encontrada")
    return {"enunciado": questao[2], "pre_codigo": questao[3]}


@app.post("/corrigir")
def corrigir(resposta: Resposta):
    """Executa o código enviado para os casos de teste da questão."""
    if obter_dados_questao(resposta.questao) is None:
        raise HTTPException(status_code=404, detail="Questão não encontrada")
    try:
        resultado = juiz(resposta.questao, resposta.codigo)
        return resultado["feedback"]
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="O código excedeu o limite de 5 segundos")


def juiz(numero_questao, codigo_aluno):
    #Esta função foi completamente escrita por mim (exceto os emoticons de gatinhos, haha)
    gatoT = "  へ   へ " + "\n   (˶ TﻌT ˶)"
    gatoF = '   /\_,,_/\ ' + '\n   =(   •ﻌ•  )=\n'
    questao = obter_dados_questao(numero_questao)
    if questao is None:
        raise KeyError(f"Questão {numero_questao} não encontrada")
    testes, gabaritos = questao[0], questao[1]
    verificacoes = []
    feedback = []
    for i in range(len(testes)):
        saida, erros, codigo_saida = executar_codigo(codigo_aluno, testes[i])
        if erros == '' and codigo_saida == 0:
            if  saida == gabaritos[i]:
                mensagem = f'{gatoF}CORRETO! \nENTRADA:{testes[i]}\nSUA SAÍDA:{saida}'
                correto = True
            else:
                mensagem = f'{gatoT}\nINCORRETO! ENTRADA:{testes[i]}\nSUA SAÍDA:{saida}\nSAÍDA ESPERADA:{gabaritos[i]}\n'
                correto = False
        else:
            mensagem = f'{gatoT}\nERRO DE EXECUÇÃO:{erros}\nENTRADA:{testes[i]}\nSAÍDA ESPERADA:{gabaritos[i]}\n'
            correto = False
        feedback.append(mensagem)
        verificacoes.append({"entrada": testes[i], "esperado": gabaritos[i],
                             "recebido": saida, "erro": erros or None,
                             "codigo_saida": codigo_saida, "correto": correto})
    corretos = sum(item["correto"] for item in verificacoes)
    return {"questao": str(numero_questao), "corretos": corretos,
            "total": len(verificacoes), "aprovado": corretos == len(verificacoes),
            "feedback": feedback, "verificacoes": verificacoes}



banco = {
    '1': [["Python", "Quikode", "A", "", "Olá mundo", "12345"], ['6\n', '7\n', '1\n', '0\n', '9\n', '5\n'], 'Receba uma string e imprima a quantidade de caracteres presentes nela.',
        '''#Este, é um comentário
#Toda linha que começa com um '#' é um comentário.
#Comentários não são lidos pelo interpretador,diferente de linhas normais.
#Aqui haverão dicas/sugestões de como realizar as questões.
#Pré-códigos são outra forma de auxiliar nos exercícios
Pré-códigos são escritos em linhas normais, como essa 
#Sinta-se à vontade para manipular comentários e pré-códigos como quiser!

texto = input()
#len()
'''
    ],

    '2': [["Python", "aeiou", "QUICKODE", "programacao", "bcdfg", "A E I O U"],['1\n', '5\n', '4\n', '5\n', '0\n', '5\n'],'Receba uma string e imprima a quantidade de vogais presentes nela. Considere letras maiúsculas e minúsculas.',
        '''
vogais = "aeiouAEIOU"
for letra in texto:
    if X in X:
        
print()'''],
    '3': [["Python", "Quikode", "12345", "A", "", "abc def"],["nohtyP\n", "edokiuQ\n", "54321\n", "A\n", "\n", "fed cba\n"],'Receba uma string e imprima essa mesma string com os caracteres em ordem inversa.',
        '''#texto[::-1]
for 
print()'''],
    '4': [['ola mundo', 'Python e legal', 'sem espacos', 'um  dois', ' ', ''],['ola-mundo\n', 'Python-e-legal\n', 'sem-espacos\n', 'um--dois\n', '-\n', '\n'],'Receba uma string e substitua todos os espaços por hífens (-).',
        '''texto = input()

#.replace("substituir isso","por isso", 1)
print()'''],
    '5': [["banana\na", "programacao\no", "Python\np", "aaaaa\na", "abcdef\nz", "\na"],['3\n', '2\n', '0\n', '5\n', '0\n', '0\n'],'Receba duas strings: a primeira contendo um texto e a segunda contendo um caractere. Imprima quantas vezes esse caractere aparece no texto.',
        ''' = input()
 = input()
 = 0

for  in texto:
    if letra == :
        contador = 1

print()'''],
    '6': [["Python", "banana", "AEIOU", "Quikode", "bcdfg", "Ola Mundo"],["Pythn\n", "bnn\n", "\n", "Qkd\n", "bcdfg\n", "l Mnd\n"],'Receba uma string e imprima outra string sem nenhuma vogal. Considere letras maiúsculas e minúsculas.',
        '''input()
#vogais = "aeiouAEIOU"
#ou
#vogais = ['a','e','i','o','u','A','E','I','O','U']

for  in :
    if  in vogais:
         += letra

print()'''],
    '7': [["Python e interessante","gato cachorro peixe","um dois tres","programacao","sol lua mar",""],['interessante\n', 'cachorro\n','dois\n','programacao\n','sol\n','\n'],'Receba uma frase e imprima a maior palavra presente nela. Caso existam palavras com o mesmo tamanho máximo, imprima a primeira.',
        '''texto = input()
palavras = .split
m = ""

for  in palavras:
    if palavra < len() or:
        m = p
print(m)'''],
    '8': [["aaabbc", "aaaaa", "abc", "aabbbaa", "112233", ""],["a3b2c1\n", "a5\n", "a1b1c1\n", "a2b3a2\n", "122232\n", "\n"],'CHEFE: Receba uma string e compacte-a substituindo sequências de caracteres iguais pelo caractere seguido da quantidade de repetições consecutivas.',
        '''
#Esta é uma questão CHEFE
# Questões como essa não oferecem dicas
# e nem pré-códigos.
# Elas exigem um pouco mais de tempo e dedicação

# Fique à vontade para voltar depois, se quiser!'''],
    '9': [["1", "5", "10", "0", "100", "20"],['1\n', '15\n', '55\n', '0\n', '5050\n', '210\n'],'Receba um número inteiro N e imprima a soma de todos os inteiros de 1 até N.',
        '''n = input()
for 

print(soma)'''],
    '10': [["1 2 3 4 5", "2 4 6 8", "1 3 5 7", "10 20 30", "0 1 2 3", "7"],['2\n', '4\n', '0\n', '3\n', '2\n', '0\n'],'Receba uma sequência de números inteiros separados por espaços e imprima quantos deles são pares.',
        '''numeros = input().
    
for  in numeros:
     = int( )
        
# '%' é um operador que divide e devolve o resto. Ex:  4 % 2 é igual a 0.
print()'''],
    '11': [["0", "1", "2", "3", "5", "6"],['1\n', '1\n', '2\n', '6\n', '120\n', '720\n'],'Receba um número inteiro não negativo N e calcule seu fatorial. Fatorial de 0 é igual a 1.',
        '''n = int(input())
fatorial = 0

for i in range(n):
    fatorial = fatorial
print(fatorial)'''],
    '12': [["1 2 3 4 5", "10 5 8 20 3", "-1 -5 -2 -10", "7", "0 0 0", "15 12 18 9"],['5\n', '20\n', '-1\n', '7\n', '0\n', '18\n'],'Receba uma sequência de números inteiros separados por espaços e imprima o maior número presente nela.',
        '''numeros = input.split

maior =
for n in numeros:
    n = int(n)

print(maior)'''],
    '13': [["123", "4567", "999", "0", "10203", "81"],['6\n', '22\n', '27\n', '0\n', '6\n', '9\n'],
        'Receba um número inteiro não negativo e imprima a soma de seus algarismos.',
        '''numero = int(input())
soma = numero

for alg in numero:
    soma = int(alg)

print(soma)'''],
    '14': [["5\n1 2 3 4 5 6 7", "10\n10 20 5 8 15", "0\n-1 0 1 2 -5", "3\n3 3 3 3", "100\n200 50 150 100", "7\n8"],['2\n', '2\n', '2\n', '0\n', '2\n', '1\n'],
        'Receba um número inteiro N e, em seguida, uma sequência de números inteiros separados por espaços. Imprima quantos números da sequência são maiores que N.',
        '''n = int(input())
numeros = input().split()
contador = 0

for numero in numeros:
    numero = int(numero)

    if numero > n:
        contador += 1

print(contador)'''],
    '15': [["2", "3", "4", "7", "1", "17"],['True\n', 'True\n', 'False\n', 'True\n', 'False\n', 'True\n'],'Receba um número inteiro maior ou igual a 1 e verifique se ele é primo. Imprima True caso seja primo e False caso contrário.',
        '''n = int()
primo = 

if n == 0:
    primo = False
else:
    for i in :
        if  % 1:
            primo =

print(primo)'''],
    '16': [["2", "5", "7", "10", "0", "9"], ['2\n4\n6\n8\n10\n', '5\n10\n15\n20\n25\n', '7\n14\n21\n28\n35\n', '10\n20\n30\n40\n50\n', '0\n0\n0\n0\n0\n', '9\n18\n27\n36\n45\n'], 'Receba um número inteiro e imprima sua tabuada de 1 até 5, apresentando cada resultado em uma linha.',
        '''#Questão Chefe!''']
}

