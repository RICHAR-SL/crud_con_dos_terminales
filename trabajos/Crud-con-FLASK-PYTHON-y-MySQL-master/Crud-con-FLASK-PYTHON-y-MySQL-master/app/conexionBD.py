
# #Importando Libreria mysql.connector para conectar Python con MySQL
# import mysql.connector

# def connectionBD():
#     mydb = mysql.connector.connect(
#         host ="localhost",
#         user ="root",
#         passwd ="",
#         database = "carros.db"
#         )
#     if mydb:
#         print ("Conexion exitosa a BD")
#         return mydb
#     else:
#         print("Error en la conexion a BD")
    

#connectionBD()
# Importando librería sqlite3 para conectar Python con SQLite
import sqlite3


import sqlite3
import os

def connectionBD():
    try:
        # Ruta absoluta hacia la base de datos dentro de /bd
        ruta_db = os.path.join(
            os.path.dirname(__file__),
            "..", "bd", "carros.db"
        )
        ruta_db = os.path.abspath(ruta_db)

        # Conexión a SQLite
        conexion = sqlite3.connect(ruta_db)
        conexion.row_factory = sqlite3.Row  # permite acceder por nombre de columna
        print("✅ Conexión exitosa a BD:", ruta_db)
        return conexion

    except Exception as e:
        print("❌ Error al conectar con la base de datos:", e)
        return None
