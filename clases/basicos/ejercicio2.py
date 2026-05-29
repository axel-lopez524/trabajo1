import math
#Programación Orientada a Objetos
class Puntos:
  def __init__(self, x1, x2, y1, y2):
    self.x1=x1
    self.x2=x2
    self.y1=y1
    self.y2=y2

  def leer_datos(self):
    self.x1=int(input('x1='))
    self.x2=int(input('x2='))
    self.y1=int(input('y1='))
    self.y2=int(input('y2='))

  def distancia(self):
    return ((self.x2-self.x1)**2 + (self.y2-self.y1)**2)**0.5

  def imprimir(self):
    print(f'd = {self.distancia()}')

