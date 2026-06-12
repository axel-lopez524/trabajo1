class Genero:
    def _init_(self, nombre, genero):
        self.nombre = nombre
        self.genero = genero

    def verificar_grupo(self):
        if self.genero == 'Hombre':
            if self.nombre[0] < 'N':
                print('Grupo A')
            else:
                print('Grupo B')

        elif self.genero == 'Mujer':
            if self.nombre[0] < 'M':
                print('Grupo A')
            else:
                print('Grupo B')

        else:
            print('Genero no valido')