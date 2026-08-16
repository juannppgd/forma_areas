from abc import ABC, abstractmethod
import math

class Forma(ABC):
    @abstractmethod
    def calcular_area(self):
        pass

class Circulo(Forma):
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):

        return math.pi * self.radio ** 2

class Cuadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):

        return self.lado ** 2

circulo = Circulo(5)

area_circulo = circulo.calcular_area()
print(f"Área del círculo: {area_circulo:.2f}")

cuadrado = Cuadrado(4)

area_cuadrado = cuadrado.calcular_area()
print(f"Área del cuadrado: {area_cuadrado}")