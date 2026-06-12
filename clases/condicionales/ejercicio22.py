class CuentaAhorros:
    def __init__(self):
        self.balance = 0.0
        self.INTERES = 0.04  # 4% fijo anual

    def pedir_deposito_inicial(self):
        self.balance = float(input("Introduce la cantidad de dinero depositada: "))

    def calcular_tres_anios(self):
        print("\nProgreso de tus ahorros con el 4% de interés anual:")
        for ano in range(1, 4):
            # Sumamos el 4% al balance actual de cada año
            self.balance = self.balance * (1 + self.INTERES)
            print(f"Balance tras el año {ano}: {self.balance:.2f}")