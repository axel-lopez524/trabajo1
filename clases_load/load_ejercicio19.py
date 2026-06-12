from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio19 import Saludador

class Ejercicio19(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = uic.loadUi("clases_load/saludador.ui")
        self.saludador = Saludador()
