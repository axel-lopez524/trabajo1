from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio5 import Sumatoria


class Ejercicio5(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio5.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Sumatoria)

    def calcular_Sumatoria(self):
        figura = Sumatoria(0) 
        figura.n = int(self.txt_n.text())
        resultado = figura.Sumatoria()
        self.lbl_resultado.setText(f'serie = {resultado}')