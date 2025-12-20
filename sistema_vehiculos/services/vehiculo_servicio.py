from typing import Optional, Dict, List
from model.vehiculo import Vehiculo
from model.conductor import Conductor


class VehiculoServicio:
    """
    Servicio de dominio para gestionar vehículos.
    Aplica SRP: maneja operaciones sobre vehículos y su relación con conductores.
    """

    def __init__(self) -> None:
        self._vehiculos: Dict[str, Vehiculo] = {}

    def registrar_vehiculo(self, vehiculo: Vehiculo) -> None:
        if vehiculo.placa in self._vehiculos:
            raise ValueError("Ya existe un vehículo con esa placa.")
        self._vehiculos[vehiculo.placa] = vehiculo

    def obtener_vehiculo(self, placa: str) -> Optional[Vehiculo]:
        return self._vehiculos.get(placa)

    def listar_vehiculos(self) -> List[Vehiculo]:
        return list(self._vehiculos.values())

    def asignar_conductor(self, placa: str, conductor: Conductor) -> None:
        vehiculo = self.obtener_vehiculo(placa)
        if vehiculo is None:
            raise ValueError("Vehículo no encontrado.")

        conductor.asignar_vehiculo(vehiculo)
        vehiculo.asignar_conductor(conductor)

    def iniciar_jornada(self, placa: str) -> None:
        vehiculo = self.obtener_vehiculo(placa)
        if vehiculo is None:
            raise ValueError("Vehículo no encontrado.")

        vehiculo.iniciar_jornada()
