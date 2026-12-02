# Codigo gerado pelo compilador Portugol (Grupo 18)

def _ler():
    # leia(): le uma linha e converte para inteiro, depois real, senao texto
    s = input()
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return s

def _div(a, b):
    # divisao inteira se os dois lados forem inteiros, real caso contrario
    if isinstance(a, int) and isinstance(b, int):
        return a // b
    return a / b

def fibonacci(n):
    _pc = 0
    while True:
        if _pc == 0:
            t0 = n <= 1
            if not t0:
                _pc = 1
                continue
            return n
        if _pc == 1:
            t1 = n - 1
            t2 = fibonacci(t1)
            t3 = n - 2
            t4 = fibonacci(t3)
            t5 = t2 + t4
            return t5
        if _pc == 2:
            pass
        break

def inicio():
    t6 = fibonacci(5)
    f = t6
    print(f)

inicio()
