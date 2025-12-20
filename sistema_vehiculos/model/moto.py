from .vehiculo import Vehiculo
from .movible import Movible

class Moto (Vehiculo, Movible):
    def __init__(self, placa:str, marca:str, color:str, soat_vigente:bool,casco_obligatorio:bool) -> None:
        super().__init__(placa, marca, color, soat_vigente)
        self._casco_obligatorio = casco_obligatorio
    
    def iniciar_jornada(self):
        if not self._casco_obligatorio:
            raise ValueError("La moto no puede inicar la jornada: El casco es obligatorio")
        if not self._soat_vigente:
            raise ValueError("La moto no puede iniciar la jornada: El SOAT es obligatorio")
        if self._conductor is None:
            raise ValueError("La moto no tiene conductor asignado.")
        
        print("*** Se inician la jornada de la moto***")
        print(f"\n-Moto placa {self._placa} inicia jornada")
        print(f"-Marca: {self._marca}\n-Color: {self._color}\n-Conductor: {self._conductor.nombre} -Licencia: {self._conductor.licencia}")
        
    def mover(self) -> None:
        print(f"\n-La moto {self._placa} se esta desplazando")
        