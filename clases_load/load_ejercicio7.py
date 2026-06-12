from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio7 import Tabla

class Ejercicio7(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio7.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Tabla)

    def calcular_Tabla(self):
        figura = Tabla(0) 
        figura.n = int(self.txt_n.text())
        resultado = figura.Tabla()
        self.lbl_resultado.setText(f'Tabla = {resultado}')
