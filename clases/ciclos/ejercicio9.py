class Palabra:
  def __init__(self):
    self.palabra = ""

  def leer_datos(self):
    self.palabra=input('palabra=')

  def imprimir(self):
    for i in range(10):
      print(self.palabra)

