class CajaPanaderia:
    def __init__(self):
        self.PRECIO_HABITUAL = 3.49
        self.DESCUENTO_PORCENTAJE = 0.60  # 60%
        self.barras_no_dia = 0

    def pedir_cantidad(self):
        self.barras_no_dia = int(input("Introduce el número de barras vendidas que no son del día: "))

    def mostrar_ticket(self):
        precio_sin_descuento = self.barras_no_dia * self.PRECIO_HABITUAL
        total_descontado = precio_sin_descuento * self.DESCUENTO_PORCENTAJE
        coste_final = precio_sin_descuento - total_descontado
        
        print(f"\n--- TICKET DE VENTA ---")
        print(f"Precio habitual por barra: {self.PRECIO_HABITUAL}€")
        print(f"Descuento aplicado por no ser fresca: {self.DESCUENTO_PORCENTAJE * 100:.0f}%")
        print(f"Total ahorrado (descuento): {total_descontado:.2f}€")
        print(f"Coste final total: {coste_final:.2f}€")