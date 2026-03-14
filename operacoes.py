import math


def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
         return "ERRO: Divisão por zero não é permitida"
    return a / b

def potencia(a, b):
    return a ** b

def raiz_quadrada(a):
    if a < 0:
        return "ERRO! Não há raiz quadrada de números negativos."
    return math.sqrt(a)