class CalculadoraInversion:
    def __init__(self):
        self.cantidad = 0.0
        self.interes_anual = 0.0
        self.anios = 0

    def pedir_datos(self):
        self.cantidad = float(input("Introduce la cantidad a invertir: "))
        self.interes_anual = float(input("Introduce el interés anual (en %): "))
        self.anios = int(input("Introduce el número de años: "))

    def calcular_y_mostrar_progresion(self):
        print(f"\nProgresión de tu inversión año tras año:")
        # Calculamos el capital para cada año usando la fórmula de interés compuesto
        for ano in range(1, self.anios + 1):
            # Fórmula: Capital = Cantidad * (1 + interes / 100) ^ ano
            capital_obtenido = self.cantidad * ((1 + self.interes_anual / 100) ** ano)
            # Redondeamos a 2 decimales para que se vea como dinero real
            print(f"Año {ano}: ${capital_obtenido:.2f}")