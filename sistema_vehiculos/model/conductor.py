from .persona import Persona
from typing import Optional
from .vehiculo import Vehiculo

class Conductor (Persona):
    def __init__(self, nombre:str, documento:str, licencia:str) -> None:
        super().__init__(nombre, documento)
        self._licencia = licencia
        
        if isinstance (licencia ,str) and licencia.strip(): 
            self._licencia = licencia.strip().upper()
        else:
            raise ValueError("La licencia no puede estar vacia ")
        
        self._vehiculo: Optional[Vehiculo] = None
        
    @property
    def licencia(self) -> str:
        return self._licencia
    def asignar_vehiculo(self,vehiculo:Vehiculo) -> None:
        if not isinstance (vehiculo,Vehiculo):
            raise ValueError("Debe asignar un vehiculo valido")
        self._vehiculo = vehiculo
    def presentar(self):
        print(f" Conductor {self.nombre} - Licencia : {self.licencia}")
       