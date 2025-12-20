from .persona import Persona
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .vehiculo import Vehiculo


class Conductor(Persona):
    def __init__(self, nombre: str, documento: str, licencia: str) -> None:
        super().__init__(nombre, documento)

        if not isinstance(licencia, str) or not licencia.strip():
            raise ValueError("La licencia no puede estar vacía")

        self._licencia = licencia.strip().upper()
        self._vehiculo: Optional["Vehiculo"] = None

    @property
    def licencia(self) -> str:
        return self._licencia

    def asignar_vehiculo(self, vehiculo: "Vehiculo") -> None:
        self._vehiculo = vehiculo

    def presentar(self) -> None:
        print(f"\n-Conductor {self.nombre} - Licencia: {self.licencia}")
