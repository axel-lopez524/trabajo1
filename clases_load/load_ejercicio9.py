from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio9 import Palabra

class Ejercicio9(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio9.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Palabra)

    def calcular_Palabra(self):
        figura = Palabra('') 
        figura.palabra = self.txt_palabra.text()
        resultado = figura.Palabra()
        self.lbl_resultado.setText(f'Palabra = {resultado}')
