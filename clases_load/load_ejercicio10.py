from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio10 import Años

class Ejercicio10(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio10.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Años)

    def calcular_Años(self):
        figura = Años(0) 
        figura.año = int(self.txt_año.text())
        resultado = figura.Años()
        self.lbl_resultado.setText(f'Años = {resultado}')
