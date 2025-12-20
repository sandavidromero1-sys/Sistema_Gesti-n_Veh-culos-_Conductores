from abc import ABC, abstractmethod
from .motor import Motor
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .conductor import Conductor


class Vehiculo(ABC):
    def __init__(self, placa: str, marca: str, color: str, soat_vigente: bool):
        self._placa = placa
        self._marca = marca
        self._color = color
        self._soat_vigente = soat_vigente
        self._motor: Optional[Motor] = None
        self._conductor: Optional["Conductor"] = None

    @abstractmethod
    def iniciar_jornada(self) -> None:
        pass

    def asignar_motor(self, motor: Motor) -> None:
        if not isinstance(motor, Motor):
            raise ValueError("Error al asignar motor")
        self._motor = motor

    def asignar_conductor(self, conductor: "Conductor") -> None:
        self._conductor = conductor

    @property
    def conductor(self) -> Optional["Conductor"]:
        return self._conductor

    @property
    def placa(self) -> str:
        return self._placa
