class sumatoria:
  def __init__(self, n):
    self.n=n

  def leer_datos(self):
    self.n=int(input('n='))


  def sumatoria(self):
    suma = 0
    for i in range(1, self.n+1):
      suma += 1 / ((2*i+1)**2)**0.5
    return suma

  def imprimir(self):
    print(f'serie={self.sumatoria()}')


#el def sumatoria me lo creo la IA yo no pude comprender bien como realizar la formula para el codigo
