class Tabla:
  def __init__(self, numero):
    self.numero= numero

  def leer_datos(self):
    self.numero=int(input('numero='))

#no entiendo por que se usa la sentencia FOR
  def tabla(self):
    for i in range(1, 11):
      print(f'{self.numero} x {i} = {self.numero * i}')

