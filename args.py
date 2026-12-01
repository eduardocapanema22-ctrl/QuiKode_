import sys

# Verifica se pelo menos um argumento foi passado
if len(sys.argv) < 3 or len(sys.argv) > 3:
    print("Uso: python3 args.py <num1> <num2>")
    sys.exit(1)

def funcao_soma_do_carinha(num1, num2):
    return int(num1) + int(num2)

soma = funcao_soma_do_carinha(int(sys.argv[1]), int(sys.argv[2]))
print(f"Soma = {soma}")
