"""
Projeto: Calculadora CLI em Python
Autor: César Amado

Descrição:
Calculadora simples executada via terminal.
Permite realizar:
- Soma
- Subtração
- Multiplicação
- Divisão
"""

def somar(a, b):
    """Retorna a soma de dois números."""
    return a + b


def subtrair(a, b):
    """Retorna a subtração de dois números."""
    return a - b


def multiplicar(a, b):
    """Retorna a multiplicação de dois números."""
    return a * b


def dividir(a, b):
    """Retorna a divisão de dois números.
       Trata erro de divisão por zero.
    """
    if b == 0:
        return "Erro: divisão por zero não é permitida."
    return a / b


def exibir_menu():
    """Exibe o menu de opções."""
    print("\n=== CALCULADORA PYTHON CLI ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")


def main():
    """Função principal que controla o fluxo da aplicação."""
    while True:
        exibir_menu()
        opcao = input("Escolha uma operação: ")

        if opcao == "0":
            print("Encerrando calculadora...")
            break

        if opcao not in ["1", "2", "3", "4"]:
            print("Opção inválida. Tente novamente.")
            continue

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Erro: digite apenas números válidos.")
            continue

        if opcao == "1":
            resultado = somar(num1, num2)
        elif opcao == "2":
            resultado = subtrair(num1, num2)
        elif opcao == "3":
            resultado = multiplicar(num1, num2)
        elif opcao == "4":
            resultado = dividir(num1, num2)

        print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
