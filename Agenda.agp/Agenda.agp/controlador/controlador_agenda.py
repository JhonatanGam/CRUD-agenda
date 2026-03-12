from modelo.persona import Persona
from vista.VistaAgenda import VistaAgenda
from persistencia.PersistenciaAgenda import PersistenciaAgenda


class ControladorAgenda:

    def __init__(self):

        self.vista = VistaAgenda()
        self.persistencia = PersistenciaAgenda()

    def iniciar(self):

        while True:

            opcion = self.vista.menu()

            if opcion == "1":

                datos = self.vista.pedir_datos()

                persona = Persona(*datos)

                self.persistencia.guardar_persona(persona)

                print("Persona guardada correctamente")

            elif opcion == "2":

                df = self.persistencia.mostrar_personas()

                self.vista.mostrar_personas(df)

            elif opcion == "3":

                print("Saliendo...")
                break

            else:
                print("Opción inválida")