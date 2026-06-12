from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio22 import CuentaAhorros

class Ejercicio22(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("clases_load/cuenta_ahorros.ui")
        self.cuenta = CuentaAhorros()
