'''
Funciones auxiliares.
'''

def ordenar_ranking_por_tiempo(ranking):
    """
    Ordena una lista (el ranking) segun el tiempo del usuario usando bubble sort
    """
    ranking_ordenado = ranking.copy()
    n = len(ranking_ordenado)
    for i in range(n):
        for j in range(0, n - i - 1):
            if ranking_ordenado[j]['tiempo'] > ranking_ordenado[j+1]['tiempo']:
                temp = ranking_ordenado[j]
                ranking_ordenado[j] = ranking_ordenado[j+1]
                ranking_ordenado[j+1] = temp
    return ranking_ordenado
    
def cargar_ranking(archivo = "archivos/ranking/ranking.csv"):
    """
    Carga el ranking desde un archivo csv.
    """
    ranking = []
    with open(archivo, 'r') as archivo_csv:
        contenido = archivo_csv.read()
    lineas = contenido.split('\n')
    for linea in lineas:
        if linea.strip() == "":
            continue
        partes = linea.split(',')
        if len(partes) == 3:
            ranking.append({
                'nombre': partes[0],
                'tiempo': float(partes[1]),
                'dibujo': partes[2]
            })
    return ranking

def guardar_ranking(ranking, archivo = "archivos/ranking/ranking.csv"):
    """
    Guarda el ranking dentro de un archivo csv
    """
    ranking_ordenado = ordenar_ranking_por_tiempo(ranking)
    ranking_ordenado = ranking_ordenado[:10]
    
    with open(archivo, 'w') as archivo_csv:
        for entrada in ranking_ordenado:
            linea = f"{entrada['nombre']}, {entrada['tiempo']}, {entrada['dibujo']}\n"
            archivo_csv.write(linea)

def agregar_al_ranking(nombre, tiempo, dibujo):
    """
    Agrega un jugador al ranking
    """
    ranking = cargar_ranking()
    
    ranking.append({
        'nombre': nombre,
        'tiempo': tiempo,
        'dibujo': dibujo
    })
    
    ranking_ordenado = ordenar_ranking_por_tiempo(ranking)
    
    posicion = None
    contador = 0
    for elemento in ranking_ordenado:
        if elemento['nombre'] == nombre and elemento['tiempo'] == tiempo and elemento['dibujo'] == dibujo:
            if contador < 10:
                posicion = contador + 1
            break
        contador += 1
        
    guardar_ranking(ranking_ordenado)
    
    return posicion