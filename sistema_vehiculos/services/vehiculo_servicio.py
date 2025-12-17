from typing import Optional,Dict,List
from model.vehiculo import Vehiculo 
from model.conductor import Conductor

class VehiculoServicio:
    
    def __init__(self) -> None:
        self._vehiculos: Dict[str,Vehiculo] = {}
        
    def registrar_vehiculo(self, vehiculo: Vehiculo) -> None:
        if vehiculo._placa in self._vehiculos:
            raise ValueError("Ya exite un vehiculo con esa placa.")
        self._vehiculos[vehiculo._placa] = vehiculo
    
    def obtener_vehiculo(self,placa:str) -> Optional[Vehiculo]:
       return self._vehiculos.get(placa)
    
    def listar_vehiculos(self) -> List[Vehiculo]:
        return list(self._vehiculos.values())
    
    def asignar_conductor(self,placa:str, conductor:Conductor) -> None:
        vehiculo = self.obtener_vehiculo(placa)
        if vehiculo is None:
            raise ValueError("Vehiculo no encontrado.")
        conductor.asignar_vehiculo(vehiculo)
    
    def iniciar_jornada(self,placa:str) -> None:
        vehiculo = self.obtener_vehiculo(placa)
        if vehiculo is None:
            raise ValueError("Vehiculo no encontrado")
        vehiculo.iniciar_jornada()
      