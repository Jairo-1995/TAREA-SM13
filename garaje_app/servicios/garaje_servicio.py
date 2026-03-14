# servicios/garaje_servicio.py

from modelos.vehiculo import Vehiculo


class GarajeServicio:

    def __init__(self):
        self.lista_vehiculos = []

# Métodos para gestionar los vehículos en el garaje

    def agregar_vehiculo(self, placa: str, marca: str, propietario: str):
        vehiculo = Vehiculo(placa, marca, propietario)
        self.lista_vehiculos.append(vehiculo)
        return vehiculo
    
# Método para obtener la lista de vehículos registrados
    def obtener_vehiculos(self):
        return self.lista_vehiculos