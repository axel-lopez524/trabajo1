class Palabra:
    def _init_(self, palabra):
        self.palabra = palabra
        self.palabra_invertida = ''

    def invertir_palabra(self):
        self.palabra_invertida = self.palabra[::-1]
        print(self.palabra_invertida)