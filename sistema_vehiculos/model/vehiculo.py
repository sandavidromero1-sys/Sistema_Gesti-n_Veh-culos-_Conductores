from abc import ABC,abstractmethod
from .motor import Motor
class Vehiculo(ABC):
    def __init__(self,placa,marca,color,soat_vigente):
        self._placa = placa
        self._marca = marca
        self._color = color 
        self._soat_vigente = soat_vigente
        self._motor = None
        
    @abstractmethod
    def iniciar_jornada(self):
        pass
    
    def asignar_motor(self, motor):
        if isinstance(motor, Motor):
          self._motor = motor  
        else:
            raise ValueError("Error al asignar motor")
            

        