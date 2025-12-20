from .vehiculo import Vehiculo
from .movible import Movible

class Camion (Vehiculo,Movible) :
    
    def __init__(self, placa:str, marca:str, color:str, soat_vigente:bool,planilla_carga:bool,peso_actual:float,peso_maximo:float):
        
        super().__init__(placa, marca, color, soat_vigente)
        self._planilla_carga = planilla_carga
        self._peso_actual = peso_actual
        self._peso_maximo = peso_maximo
       
    def iniciar_jornada(self) -> None:
        if not self._planilla_carga:
            raise ValueError("El camion no puede inicar la jornada: La planilla de carga es obligatoria.")
        if not self._soat_vigente:
            raise ValueError("El camion no puede inicar la jornada: El soat es obligatorio")
        if self._peso_actual > self._peso_maximo:
            raise ValueError("El camion no puede iniciar la jornada: El peso es mayor al maximo permitido")
        if self._conductor is None:
            raise ValueError("El camión no tiene conductor asignado.")
        
        print("*** Se inician la jornada del camion ***")
        print(f"\n-Camión placa {self._placa} inicia jornada")
        print(f"-Marca: {self._marca}\n-Color: {self._color}\n-Conductor: {self._conductor.nombre} - Licencia: {self._conductor.licencia}")
        print(f"*Carga: {self._peso_actual} kg / Máx: {self._peso_maximo} kg")
        
    def mover(self) -> None:
        print(f"-El camion de placa  {self._placa} se esta desplazando") 
     
    