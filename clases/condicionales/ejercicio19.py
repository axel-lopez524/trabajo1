class Saludador:
    def __init__(self):
        self.nombre = ""

    def pedir_nombre(self):
        self.nombre = input("Introduce tu nombre: ")

    def saludar(self):
        print(f"¡Hola {self.nombre}!")