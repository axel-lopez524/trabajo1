class DivisorEnteros:
    def __init__(self):
        self.dividendo = 0
        self.divisor = 0

    def pedir_numeros(self):
        self.dividendo = int(input("Introduce el primer número entero (dividendo): "))
        self.divisor = int(input("Introduce el segundo número entero (divisor): "))

    def mostrar_division(self):
        if self.divisor == 0:
            print("Error: No se puede dividir entre cero.")
            return
            
        cociente = self.dividendo // self.divisor  # División entera
        resto = self.dividendo % self.divisor      # Residuo
        
        print(f"El cociente de la división es: {cociente}")
        print(f"El resto de la división es: {resto}")