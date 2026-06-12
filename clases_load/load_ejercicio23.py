from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio23 import CajaPanaderia

class Ejercicio23(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("clases_load/caja_panaderia.ui")
        self.caja = CajaPanaderia()
