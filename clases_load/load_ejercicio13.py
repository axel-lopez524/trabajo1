from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio13 import CalculadoraInversion

class Ejercicio13(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio13.ui', self)
        
        self.calcular.clicked.connect(self.calcular_CalculadoraInversion)

    def calcular_CalculadoraInversion(self):
        figura = CalculadoraInversion(0, 0, 0) 
        figura.cantidad = int(self.txt_cantidad.text())
        figura.interes_anual = int(self.txt_interes.text())
        figura.anios = int(self.txt_anios.text())
        resultado = figura.CalculadoraInversion()
        self.lbl_resultado.setText(f'Valor futuro: {resultado}')
