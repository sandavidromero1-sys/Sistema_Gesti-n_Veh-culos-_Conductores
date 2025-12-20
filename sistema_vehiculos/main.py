from model.motor import Motor
from model.moto import Moto
from model.carro import Carro
from model.camion import Camion
from model.conductor import Conductor
from services.vehiculo_servicio import VehiculoServicio


def main() -> None:
    try:
        servicio = VehiculoServicio()

        # ===== Moto =====
# *** Se crea el objeto Moto ***
        motor_moto = Motor("Gasolina", 200)
        moto = Moto("ABC123", "Yamaha", "Negro", True, casco_obligatorio=True)
        moto.asignar_motor(motor_moto)

        # ===== Carro =====
# *** Se crea el objeto carro ***
        motor_carro = Motor("Gasolina", 1600)
        carro = Carro("DEF456", "Toyota", "Blanco", True, True)
        carro.asignar_motor(motor_carro)

        # ===== Camión =====            
# *** Se crea el objeto camion ***
        motor_camion = Motor("Diésel", 5000)
        camion = Camion("GHI789", "Volvo", "Azul", True, True, 8000, 10000)
        camion.asignar_motor(motor_camion)

        # ===== Registro de vehículos =====
#*** Se registran los vehículos en el sistema ***
        servicio.registrar_vehiculo(moto)
        servicio.registrar_vehiculo(carro)
        servicio.registrar_vehiculo(camion)

        # ===== Conductores =====
        print("\n*** Se crean los conductores ***")
        conductor1 = Conductor("Carlos Pérez", "12345678", "B1")
        conductor2 = Conductor("Ana Gómez", "87654321", "C2")
        conductor3 = Conductor("Fran Gonzales", "80414324", "C3")

        conductor1.presentar()
        conductor2.presentar()
        conductor3.presentar()

        # ===== Asignación de conductores =====
        print("\n***Se asignan los conductores a los vehículos ***")
        servicio.asignar_conductor("ABC123", conductor1)
        servicio.asignar_conductor("DEF456", conductor2)
        servicio.asignar_conductor("GHI789", conductor3)

        # ===== Iniciar jornadas =====
       
        servicio.iniciar_jornada("ABC123")
        servicio.iniciar_jornada("DEF456")
        servicio.iniciar_jornada("GHI789")

        # ===== Polimorfismo =====
        print("\n*** Se recorre la lista de vehículos (Polimorfismo) ***")
        for vehiculo in servicio.listar_vehiculos():
            vehiculo.mover()

    except ValueError as error:
        print(f"Error de negocio: {error}")
    except Exception as error:
        print(f"Error inesperado: {error}")


if __name__ == "__main__":
    main()
