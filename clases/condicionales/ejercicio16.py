class Cant_letra(object):
    def _init_(self, palabra, letra):
        self.palabra = palabra
        self.letra = letra
        self.contador = 0

    def contar_letra(self):
        for i in range(len(self.palabra)):
            if self.palabra[i] == self.letra:
                self.contador += 1

        print(f'La letra {self.letra} aparece {self.contador} veces en la palabra {self.palabra}')