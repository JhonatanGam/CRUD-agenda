class VistaAgenda:

    def pedir_datos(self):

        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        fecha = input("Fecha de nacimiento: ")
        sexo = input("Sexo: ")
        telefono = input("Telefono: ")
        id_persona = input("ID: ")

        return nombre, apellido, fecha, sexo, telefono, id_persona

    def mostrar_personas(self, df):

        print("\nAGENDA\n")
        print(df)

    def menu(self):

        print("\n1. Agregar persona")
        print("2. Mostrar agenda")
        print("3. Salir")

        return input("Seleccione opción: ")