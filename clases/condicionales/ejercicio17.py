class Division:
  def _init_(self, dividendo, divisor):
    self.dividendo = dividendo
    self.divisor = divisor
    self.cociente = 0
    self.resto = 0

  def dividir(self):
    if self.divisor != 0:
      self.cociente = self.dividendo // self.divisor
      self.resto = self.dividendo % self.divisor
      print(f'Cociente = {self.cociente}')
      print(f'Resto = {self.resto}')
    else:
      print('Error: el divisor no puede ser cero')
      print('No se puede dividir por cero')