class Años:
  def __init__(self,edad=0):
    self.edad = edad

  def leer_datos(self):
    self.edad=int(input('edad='))

  def imprimir(self):
    for i in range(1, self.edad+1):
      print(f'Has cumplido {i} años')

