from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio21 import DivisorEnteros

class Ejercicio21(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("clases_load/divisor_enteros.ui")
        self.calcular.clicked.connect(self.calcular_division)

    def calcular_division(self):
        divisor_enteros = DivisorEnteros()
        divisor_enteros.dividendo = int(self.txt_dividendo.text())
        divisor_enteros.divisor = int(self.txt_divisor.text())
        
        if divisor_enteros.divisor != 0:
            resultado = divisor_enteros.dividendo / divisor_enteros.divisor
            self.lbl_resultado.setText(f'El resultado de la división es: {resultado}')
        else:
            self.lbl_resultado.setText('Error: El divisor no puede ser cero.')
