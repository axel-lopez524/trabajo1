from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio11 import BuscadorImpares

class Ejercicio11(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio11.ui', self)
        
        self.calcular.clicked.connect(self.calcular_BuscadorImpares)

    def calcular_BuscadorImpares(self):
        figura = BuscadorImpares(0) 
        figura.numero = int(self.txt_numero.text())
        resultado = figura.BuscadorImpares()
        self.lbl_resultado.setText(f'Número impar más cercano a {figura.numero} es: {resultado}')
