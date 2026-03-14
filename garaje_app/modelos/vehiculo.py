# modelos/vehiculo.py
# Modelo de datos para representar un vehículo
class Vehiculo:

    def __init__(self, placa: str, marca: str, propietario: str):
        self.placa = placa
        self.marca = marca
        self.propietario = propietario
# Encapsulamiento con propiedades
        @property
        def placa(self):
            return self.__placa

        @placa.setter
        def placa(self, placa):
            self.__placa = placa

        @property
        def marca(self):
            return self.__marca
        @marca.setter
        def marca(self, marca):
            self.__marca = marca

        @property
        def propietario(self):
            return self.__propietario

        @propietario.setter
        def propietario(self, propietario):
            self.__propietario = propietario
# Método para obtener los datos del vehículo como una lista
    def obtener_datos(self):
        return [self.placa, self.marca, self.propietario]