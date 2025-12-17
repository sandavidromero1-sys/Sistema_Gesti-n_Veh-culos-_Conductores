from .vehiculo import Vehiculo
from .movible import Movible

class Carro (Vehiculo,Movible):
    def __init__(self, placa:str, marca:str, color:str, soat_vigente:bool,revision_tecnomecanica_vigente:bool) -> None:
        super().__init__(placa, marca, color, soat_vigente)
        self._revision_tecnomecanica_vigente = revision_tecnomecanica_vigente
        
    def iniciar_jornada(self):
        if not self._revision_tecnomecanica_vigente:
            raise ValueError("El carro no puede inicar la jornada: La revision tecnomecanica es obligatoria.")
        if not self._soat_vigente:
            raise ValueError("El carro no puede inicar la jornada: El soat es obligatorio")
        
        print(f"El carro de placa {self._placa} iniciara la  jornada correctamente.")
        
    def mover(self) -> None:
        print(f"El carro de placa  {self._placa} se esta desplazando")