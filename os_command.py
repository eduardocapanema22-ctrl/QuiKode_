import subprocess

def executar_codigo(codigo, entrada):
    #Esta função foi uma mistura de uma que encontrei na internet com alterações pequenas feitas pelo ChatGPT.
    if not entrada.endswith('\n'):
        entrada += '\n'
    result = subprocess.run(
    ["python3", "-c", codigo],
    capture_output=True,
    text=True,
    timeout=5,
    input=entrada,
    )

    return result.stdout, result.stderr, result.returncode

# saida, erros, codigo_saida = executar_codigo(codigo_aluno, 'entrada1\nentrada2...')

#print("Output:", saida)
#print("Errors:", erros)
#print("Exit Code:", codigo_saida)
