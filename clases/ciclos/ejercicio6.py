import math

class sumatoria:
  def __init__(self, n):
    self.n=n

  def leer_datos(self):
    self.n=int(input('n='))


  def sumatoria(self):
    suma = 0
    for k in range(1, self.n+1):
      suma += (1 / (math.e)**k)
    # The sum needs to be multiplied by 1/3 according to the problem statement
    return (1/3) * suma

  def imprimir(self):
    print(f'serie={self.sumatoria()}')

