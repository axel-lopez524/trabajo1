from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio18 import Genero

class Ejercicio18(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio18.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Genero)

    def calcular_Genero(self):
        figura = Genero() 
        figura.nombre = self.txt_nombre.text()
        figura.genero = self.txt_genero.text()
        Genero =figura.genero()
        self.lbl_resultado.setText(f'{figura.nombre} es {figura.resultado}')
