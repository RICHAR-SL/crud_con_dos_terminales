# from random import sample
# from conexionBD import *  #Importando conexion BD



# #Creando una funcion para obtener la lista de carros.
# def listaCarros():
#     conexion_MySQLdb = connectionBD() #creando mi instancia a la conexion de BD
#     cur      = conexion_MySQLdb.cursor(dictionary=True)

#     querySQL = "SELECT * FROM carros ORDER BY id DESC"
#     cur.execute(querySQL) 
#     resultadoBusqueda = cur.fetchall() #fetchall () Obtener todos los registros
#     totalBusqueda = len(resultadoBusqueda) #Total de busqueda
    
#     cur.close() #Cerrando conexion SQL
#     conexion_MySQLdb.close() #cerrando conexion de la BD    
#     return resultadoBusqueda




# def updateCarro(id=''):
#         conexion_MySQLdb = connectionBD()
#         cursor = conexion_MySQLdb.cursor(dictionary=True)
        
#         cursor.execute("SELECT * FROM carros WHERE id = %s LIMIT 1", [id])
#         resultQueryData = cursor.fetchone() #Devolviendo solo 1 registro
#         return resultQueryData
    
    
    
# def registrarCarro(marca='', modelo='', year='', color='', puertas='', favorito='', nuevoNombreFile=''):       
#         conexion_MySQLdb = connectionBD()
#         cursor           = conexion_MySQLdb.cursor(dictionary=True)
            
#         sql         = ("INSERT INTO carros(marca, modelo, year, color, puertas, favorito, foto) VALUES (%s, %s, %s, %s, %s, %s, %s)")
#         valores     = (marca, modelo, year, color, puertas, favorito, nuevoNombreFile)
#         cursor.execute(sql, valores)
#         conexion_MySQLdb.commit()
#         cursor.close() #Cerrando conexion SQL
#         conexion_MySQLdb.close() #cerrando conexion de la BD
        
#         resultado_insert = cursor.rowcount #retorna 1 o 0
#         ultimo_id        = cursor.lastrowid #retorna el id del ultimo registro
#         return resultado_insert
  

# def detallesdelCarro(idCarro):
#         conexion_MySQLdb = connectionBD()
#         cursor = conexion_MySQLdb.cursor(dictionary=True)
        
#         cursor.execute("SELECT * FROM carros WHERE id ='%s'" % (idCarro,))
#         resultadoQuery = cursor.fetchone()
#         cursor.close() #cerrando conexion de la consulta sql
#         conexion_MySQLdb.close() #cerrando conexion de la BD
        
#         return resultadoQuery
    
    
# def recibeActualizarCarro(marca, modelo, year, color, puertas, favorito, foto_carro, idCarro):
#     try:
#         with connectionBD() as conexion_MySQLdb:
#             with conexion_MySQLdb.cursor(dictionary=True) as cur:
#                 # Base de la consulta SQL
#                 query_base = """
#                     UPDATE carros
#                     SET 
#                         marca = %s,
#                         modelo = %s,
#                         year = %s,
#                         color = %s,
#                         puertas = %s,
#                         favorito = %s
#                 """
#                 params = [marca, modelo, year, color, puertas, favorito]

#                 # Agregar campo de foto solo si se envió
#                 if foto_carro:
#                     query_base += ", foto = %s"
#                     params.append(foto_carro)

#                 # Condición WHERE
#                 query_base += " WHERE id = %s"
#                 params.append(idCarro)

#                 # Ejecutar la consulta
#                 cur.execute(query_base, params)
#                 conexion_MySQLdb.commit()

#                 # Retornar el número de filas afectadas
#                 return cur.rowcount or 0
#     except Exception as e:
#         print(f"Ocurrió un error en recibeActualizarCarro: {e}")
#         return 0
    

# #Crear un string aleatorio para renombrar la foto 
# # y evitar que exista una foto con el mismo nombre
# def stringAleatorio():
#     string_aleatorio = "0123456789abcdefghijklmnopqrstuvwxyz_"
#     longitud         = 20
#     secuencia        = string_aleatorio.upper()
#     resultado_aleatorio  = sample(secuencia, longitud)
#     string_aleatorio     = "".join(resultado_aleatorio)
#     return string_aleatorio















#SQLITE3
from random import sample
from conexionBD import *  # Importa la conexión SQLite


# ✅ Listar todos los carros
def listaCarros():
    conexion = connectionBD()
    cur = conexion.cursor()

    querySQL = "SELECT * FROM carros ORDER BY id DESC"
    cur.execute(querySQL)
    resultado = [dict(row) for row in cur.fetchall()]  # Convierte Row a dict

    cur.close()
    conexion.close()
    return resultado


# ✅ Obtener un carro por ID
def updateCarro(id=''):
    conexion = connectionBD()
    cur = conexion.cursor()

    cur.execute("SELECT * FROM carros WHERE id = ? LIMIT 1", (id,))
    resultado = cur.fetchone()
    cur.close()
    conexion.close()

    return dict(resultado) if resultado else None


# ✅ Registrar un nuevo carro
def registrarCarro(marca='', modelo='', year='', color='', puertas='', favorito='', nuevoNombreFile=''):
    conexion = connectionBD()
    cur = conexion.cursor()

    sql = "INSERT INTO carros (marca, modelo, year, color, puertas, favorito, foto) VALUES (?, ?, ?, ?, ?, ?, ?)"
    valores = (marca, modelo, year, color, puertas, favorito, nuevoNombreFile)
    cur.execute(sql, valores)
    conexion.commit()

    filas = cur.rowcount
    cur.close()
    conexion.close()
    return filas


# ✅ Detalles de un carro específico
def detallesdelCarro(idCarro):
    conexion = connectionBD()
    cur = conexion.cursor()

    cur.execute("SELECT * FROM carros WHERE id = ?", (idCarro,))
    resultado = cur.fetchone()
    cur.close()
    conexion.close()

    return dict(resultado) if resultado else None


# ✅ Actualizar datos de un carro existente
def recibeActualizarCarro(marca, modelo, year, color, puertas, favorito, foto_carro, idCarro):
    try:
        conexion = connectionBD()
        cur = conexion.cursor()

        query_base = """
            UPDATE carros
            SET 
                marca = ?,
                modelo = ?,
                year = ?,
                color = ?,
                puertas = ?,
                favorito = ?
        """
        params = [marca, modelo, year, color, puertas, favorito]

        if foto_carro:
            query_base += ", foto = ?"
            params.append(foto_carro)

        query_base += " WHERE id = ?"
        params.append(idCarro)

        cur.execute(query_base, params)
        conexion.commit()
        filas_afectadas = cur.rowcount

        cur.close()
        conexion.close()
        return filas_afectadas
    except Exception as e:
        print(f"⚠️ Error en recibeActualizarCarro: {e}")
        return 0


# ✅ Generar string aleatorio para nombres de archivo
def stringAleatorio():
    caracteres = "0123456789abcdefghijklmnopqrstuvwxyz_"
    longitud = 20
    resultado = "".join(sample(caracteres.upper(), longitud))
    return resultado





