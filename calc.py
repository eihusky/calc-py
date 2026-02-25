numero1 = float(input("Digite um numero: "))
numero2 = float(input("Digite o segundo numero: "))

if operacao == "+":
    print("Resultado:", numero1 + numero2)

elif operacao == "-":
    print("Resultado:", numero1 - numero2)

elif operacao == "*":
    print("Resultado:", numero1 * numero2)

elif operacao == "-":
    print("Resultado:", numero1 - numero2)

elif operacao == "/":
    if numero2 == 0:
        print("Nao se pode dividir por 0")
    else:
        print("Resultado:", numero1 / numero2)
