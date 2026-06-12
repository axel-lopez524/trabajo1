from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio20 import CalculadoraIMC

class Ejercicio20(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("clases_load/calculadora_imc.ui")
        self.calculadora = CalculadoraIMC()
