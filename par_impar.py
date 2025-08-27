def par_o_impar(numero):
    if numero % 2 == 0:
        return f"El número {numero} es par."
    else:
        return f"El número {numero} es impar."

if __name__ == "__main__":
    try:
        numero = int(input("Introduce un número entero: "))
        print(par_o_impar(numero))
    except ValueError:
        print("Por favor, introduce un número entero válido.")
