class BuscadorImpares:
    def __init__(self):
        self.numero_limite = 0

    def pedir_numero(self):
        self.numero_limite = int(input("Introduce un número entero positivo: "))

    def mostrar_impares(self):
        impares = []
        # Recorremos desde 1 hasta el número límite
        for i in range(1, self.numero_limite + 1):
            if i % 2 != 0:  # Si el residuo es diferente de 0, es impar
                impares.append(str(i))
        
        # Unimos la lista de números usando una coma y un espacio como separador
        resultado = ", ".join(impares)
        print(f"Números impares: {resultado}")