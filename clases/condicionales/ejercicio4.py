class Recta:
  def __init__(self, x1, x2, y1, y2):
    self.x1 = x1
    self.x2 = x2
    self.y1 = y1
    self.y2 = y2

  def leer_datos(self):
    self.x1 = int(input('x1='))
    self.x2 = int(input('x2='))
    self.y1 = int(input('y1='))
    self.y2 = int(input('y2='))

  def pendiente(self):
    # Prevent division by zero if x1 == x2
    if self.x2 - self.x1 == 0:
      return float('inf') # Or handle as an error, depending on requirements
    return (self.y2 - self.y1) / (self.x2 - self.x1)

  def imprimir(self):
    print(f'm = {self.pendiente()}')


