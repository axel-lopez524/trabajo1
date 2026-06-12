class VerificadorPrimos:
    def __init__(self):
        self.numero = 0

    def pedir_numero(self):
        self.numero = int(input("Introduce un número entero: "))

    def es_primo(self):
        # Los números menores o iguales a 1 no son primos
        if self.numero <= 1:
            return False
        
        # Verificamos si tiene algún divisor desde 2 hasta la raíz cuadrada del número
        # (Es un truco matemático para hacerlo mucho más eficiente)
        for i in range(2, int(self.numero ** 0.5) + 1):
            if self.numero % i == 0:
                return False  # Si se puede dividir de forma exacta, no es primo
                
        return True  # Si no encontró divisores, es primo

    def mostrar_resultado(self):
        if self.es_primo():
            print(f"El número {self.numero} SÍ es un número primo.")
        else:
            print(f"El número {self.numero} NO es un número primo.")