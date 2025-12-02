import os

def ordenar_ranking_por_tiempo(ranking):
    """
    Ordena una lista de ranking por tiempo usando buble sort
    """
    #use la funcion 2 veces en las otras funciones asi que, para respetar el fundamento DRY
    #cree una nueva funcion auxiliar
    ranking_ordenado = ranking.copy()
    
    # Bubble sort
    n = len(ranking_ordenado)
    for i in range(n):
        for j in range(0, n - i - 1):
            # si el tiempo del elemento acutal es mayor que el siguiente, intercambiar
            if ranking_ordenado[j]['tiempo'] > ranking_ordenado[j+1]['tiempo']:
                #intercambiar
                temp = ranking_ordenado[j]
                ranking_ordenado[j] = ranking_ordenado[j+1]
                ranking_ordenado[j+1] = temp
    
    return ranking_ordenado
    
def cargar_ranking(archivo = "archivos/ranking/ranking.csv"):
    """
    Carga el ranking desde un archivo csv.
    """
    ranking = []
    
    with open(archivo, 'r') as f:
        contenido = f.read()
        
    lineas = contenido.split('\n')
    
    for linea in lineas:
        if linea.strip() == "":
            continue
        
        #darle formato al texto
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
    #ordenar por tiempo (menor tiempo es mejor)
    #tengo que buscar como hacer esto
    ranking_ordenado = ordenar_ranking_por_tiempo(ranking)

    #limitar el ranking al top 10
    ranking_ordenado = ranking_ordenado[:10]
    
    #guardar
    with open(archivo, 'w') as f:
        for entrada in ranking_ordenado:
            linea = f"{entrada['nombre']}, {entrada['tiempo']}, {entrada['dibujo']}\n"
            f.write(linea)
            
def agregar_al_ranking(nombre, tiempo, dibujo):
    """
    Agrega un jugador al ranking
    """
    #cargar el ranking
    ranking = cargar_ranking()
    
    #agregar jugador al ranking
    ranking.append({
        'nombre': nombre,
        'tiempo': tiempo,
        'dibujo': dibujo
    })
    
    #ordenar el ranking
    #tengo que buscar como hacer esto
    ranking_ordenado = ordenar_ranking_por_tiempo(ranking)
    
    #encontrar posicion 
    posicion = None
    for i, entrada in enumerate(ranking_ordenado):
        if entrada['nombre'] == nombre and entrada['tiempo'] == tiempo and entrada['dibujo'] == dibujo:
            if i < 10:
                posicion = i + 1
            break
        
    #guardar el ranking
    guardar_ranking(ranking_ordenado)
    
    return posicion