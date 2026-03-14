import operacoes

def mostrar_menu():
    print("\nEscolha uma Operação")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Potência")
    print("6 - Raiz Quadrada")
    print("0 - Sair")

def obter_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Por favor, digite um número válido.")

print("Seja bem-vindo a Calculadora em Python!")

while True:
    mostrar_menu()
    escolha = input("Digite a sua escolha: ")

    if escolha == "0":
        print("Saindo da calculadora, Até Logo!")
        break

    if escolha in ["1", "2", "3", "4", "5"]:
        numero1 = obter_numero("Digite o primeiro número: ")
        numero2 = obter_numero("Digite o segundo número: ")

    if escolha == "1":
        resultado = operacoes.somar(numero1, numero2)
        print(f"Resultado: {numero1} + {numero2} = {resultado}")
    elif escolha == "2":
        resultado = operacoes.subtrair(numero1, numero2)
        print(f'Resultado: {numero1} - {numero2} = {resultado}')
    elif escolha == "3":
        resultado = operacoes.multiplicar(numero1, numero2)
        print(f'Resultado: {numero1} * {numero2} = {resultado}')
    elif escolha == "4":
        resultado = operacoes.dividir(numero1, numero2)
        print(f'Resultado: {numero1} / {numero2} = { resultado}')
    elif escolha == "5":
        resultado = operacoes.potencia(numero1, numero2)
        print(f'Resultado: {numero1} ** {numero2} = {resultado}')
    elif escolha == "6":
        numero1 = obter_numero("Digite um número maior ou igual a zero: ")
        resultado = operacoes.raiz_quadrada(numero1)
        print(f"Resultado: Raiz quadrada de {numero1} = {resultado}")
    else:
        print("Opção inválida! Tente novamente!")

