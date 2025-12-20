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
        if self._conductor is None:
            raise ValueError("El carro no tiene conductor asignado ")
        
        print("\n*** Se inician la jornada del carro***")
        print(f"\n-Carro placa {self.placa} inicia jornada.")
        print(f"-Marca:{self._marca}\n-Color:{self._color}\n-Conductor: {self.conductor.nombre} - Licencia: {self.conductor.licencia}\n")

    def mover(self) -> None:
        print(f"-El carro de placa  {self.placa} se esta desplazando")