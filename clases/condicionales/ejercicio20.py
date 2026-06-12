class CalculadoraIMC:
    def __init__(self):
        self.peso = 0.0
        self.estatura = 0.0
        self.imc = 0.0

    def pedir_datos(self):
        self.peso = float(input("Introduce tu peso en kg (ej. 75.5): "))
        self.estatura = float(input("Introduce tu estatura en metros (ej. 1.75): "))

    def calcular_imc(self):
        # Fórmula del IMC: peso / estatura^2
        self.imc = round(self.peso / (self.estatura ** 2), 2)

    def interpretar_resultado(self):
        print(f"\nTu índice de masa corporal es {self.imc}")
        
        if self.imc < 18.5:
            clasificacion = "Bajo peso"
        elif 18.5 <= self.imc <= 24.9:
            clasificacion = "Normal"
        elif 25.0 <= self.imc <= 29.9:
            clasificacion = "Sobrepeso"
        else:
            clasificacion = "Obesidad"
            
        print(f"Nivel de peso: {clasificacion}")