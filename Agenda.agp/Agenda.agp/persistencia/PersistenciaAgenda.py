import pandas as pd
import os

class PersistenciaAgenda:

    ruta_carpeta = "persistencia"
    ruta_archivo = os.path.join(ruta_carpeta, "agenda.xlsx")

    def __init__(self):

        if not os.path.exists(self.ruta_carpeta):
            os.makedirs(self.ruta_carpeta)

        if not os.path.exists(self.ruta_archivo):
            df = pd.DataFrame(columns=[
                "Nombre","Apellido","FechaNacimiento","Sexo","Telefono","ID"
            ])
            df.to_excel(self.ruta_archivo, index=False)

    def guardar_persona(self, persona):

        df = pd.read_excel(self.ruta_archivo)

        nueva_fila = {
            "Nombre": persona.nombre,
            "Apellido": persona.apellido,
            "FechaNacimiento": persona.fecha_nacimiento,
            "Sexo": persona.sexo,
            "Telefono": persona.telefono,
            "ID": persona.id_persona
        }

        df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)

        df.to_excel(self.ruta_archivo, index=False)

    def mostrar_personas(self):

        df = pd.read_excel(self.ruta_archivo)

        return df