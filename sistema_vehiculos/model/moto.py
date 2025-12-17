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
        
        print(f"La moto de placa {self._placa} iniciara la jornada correctamente.")
        
    def mover(self) -> None:
        print(f"La moto {self._placa} se esta desplazando")
        