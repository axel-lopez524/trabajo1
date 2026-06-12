import math

class Funciones:
  def __init__(self, x, mu, sigma):
    self.x=x
    self.mu=mu
    self.sigma=sigma

  def leer_datos(self):
    self.x=int(input('x='))
    self.mu=int(input('mu='))
    self.sigma=int(input('sigma='))

  def funciones(self):
    self.fx = (1 / (math.sqrt(2 * math.pi * self.sigma))) * (math.e**(0.5 * (((self.x - self.mu) / self.sigma)**2)))
    return self.fx

  def imprimir(self):
    print(f'fx={self.funciones()}')

