from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio15 import Palabra

class Ejercicio15(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio15.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Palabra)

    def calcular_Palabra(self):
        figura = Palabra('') 
        figura.palabra = self.txt_palabra.text()
        figura.invertir_palabra()
        self.lbl_resultado.setText(f'La palabra invertida es: {figura.palabra_invertida}')
        
