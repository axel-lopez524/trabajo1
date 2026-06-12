class InversorFrases:
    def __init__(self):
        self.frase = ""

    def pedir_frase(self):
        self.frase = input("Introduce una frase: ")

    def invertir_y_mostrar(self):
        # Usamos el slicing de Python [:: -1] para invertir la cadena fácilmente
        frase_invertida = self.frase[::-1]
        print(f"Frase invertida: {frase_invertida}")