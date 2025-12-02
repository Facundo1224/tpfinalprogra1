"""
Logica del Nonograma
(No importa PyGame - logica pura)
"""

import os, random # para seleccionar un nonograma aleatorio

def crear_tablero_vacio():
    
    """
    Crea una matriz 15x15 llena de ceros
    """
    
    tablero = []
    
    for fila in range(15):
        fila_nueva = []
        for columna in range(15):
            fila_nueva.append(0)
        tablero.append(fila_nueva)
    return tablero

def cargar_solucion(ruta_archivo):
    
    tablero = []
    
    with open(ruta_archivo, 'r') as archivo:
        contenido = archivo.read()
    
    lineas = contenido.split('\n') #Separa el contenido del csv en filas
    
    for linea in lineas:
        #ignorar lineas vacias (me tiraba error de que no puedo convertir int un string vacio)
        if linea.strip() == "":
            continue
        valores = linea.split(',') #Quita las comas, dejando solo el string con 1 o 0's
        fila = [int(valor) for valor in valores] #Convierte los strings del csv a entero
        tablero.append(fila)
        
    return tablero

def alternar_celda(estado_tablero, fila, columna):
    """
    Cambia el estado de una celda de 0 a 1.
    0 = inactiva (no pintada)
    1 = activa (pintada)
    """
    estado_tablero[fila][columna] = 1 - estado_tablero[fila][columna]
    
def detectar_error(estado_tablero, solucion, fila, columna):
    """
    Detecta si una celda fue pintada incorrectamente.
    """
    if estado_tablero[fila][columna] == 1 and solucion[fila][columna] == 0:
        return True
    
    return False

def verificar_completado(estado_tablero, solucion):
    """
    Verifica si el jugador completo correctamente el nonograma
    """
    # Recorrer toda la matriz
    for fila in range(len(solucion)):
        for columna in range(len(solucion[0])):
            if solucion[fila][columna] == 1:
                if estado_tablero[fila][columna] != 1:
                    return False
    return True

def generar_pistas_lista(lista):
    """
    Genera las pistas de una sola fila o columna (Funcion generica)
    """
    pistas = [] # Lista donde se guardan los numeros (las pistas)
    contador = 0 # Contador para el "bloque actual"
    
    for celda in lista:
        
        if celda == 1:
            contador += 1
            
        else:
            if contador > 0:
                pistas.append(contador)
                contador = 0
            
    if contador > 0:
        pistas.append(contador)
    
    if len(pistas) == 0:
        return [0]
    
    return pistas

def generar_todas_las_pistas(matriz_solucion):
    """
    Genera pistas para todas las filas y columnas
    """
    
    pistas_filas = []
    pistas_columnas = []
    
    #Generar pistas de filas
    for fila in matriz_solucion:
        pista = generar_pistas_lista(fila)
        pistas_filas.append(pista)
        
    #Generar pistas de columnas
    numero_de_columnas = len(matriz_solucion[0])
    
    for indice_columna in range(numero_de_columnas):
        #extraer la columna
        columna = [matriz_solucion[fila][indice_columna] for fila in range(len(matriz_solucion))]
        
        #generar pistas de esa columna
        pista = generar_pistas_lista(columna)
        pistas_columnas.append(pista)
    
    #retorno las pistas como diccionarios para facil acceso
    return{'filas': pistas_filas, 'columnas': pistas_columnas}
    #print [fila[0] for fila in matriz]
    
def obtener_nonograma_aleatorio():
    """
    Selecciona un archivo csv aleatorio de la carpeta de dibujos
    """
    #ejemplo que consigue todos los archivos que terminan en .txt de un directorio
    #directory = '/path/to/folder'
    #txt_files = [f for f in os.listdir(directory) if f.endswith('.txt')]
    #print(txt_files)
    
    nonogramas = [f for f in os.listdir("archivos/dibujos") if f.endswith('.csv')]
    
    nonograma_elegido =random.choice(nonogramas)
    #tengo que devolver el path al main para que elija el nonograma
    return os.path.join("archivos/dibujos", nonograma_elegido)