import pygame, sys, random, time, os
#from pygame.locals import *
#from pygame.surface import *
from funciones.constantes import *
from funciones.graficos import *
from funciones.logica_juego import *
from funciones.menus import *

    # Estructura basica del juego:
    # 1) Inicializacion
    # 2) Bucle principal
    # 3) Gestionar eventos
    # 4) Actualizar el juego
    # 5) Dibujar en pantalla
    # 6) Actualizar la pantalla

#ahora que agregue los menus, tengo que agregar una funcion que inicie un juego
#por fuera del main
def iniciar_partida(ventana, fuentes):
    """
    Ejecuta una partida del juego
    """
    reloj = pygame.time.Clock()
    
    #cargar nonograma aleatorio
    ruta_nonograma = obtener_nonograma_aleatorio()
    #cargar solucion del nonograma seleccionado
    solucion = cargar_solucion(ruta_nonograma)
    
    #generar pistas
    pistas = generar_todas_las_pistas(solucion)
    pistas_filas = pistas['filas']
    pistas_columnas = pistas['columnas']
    
    #crear tablero del juego (vacio)
    estado_tablero = crear_tablero_vacio()
    
    #variables del juego
    vidas = 3
    tiempo_inicio = time.time()
    jugando = True
    lag_activado = False
    tiempo_fin_lag = 0
    
    #inicializar musica
    pygame.mixer.music.load("archivos/sonidos/balatrobosstheme.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)
    
    # GAME LOOP
    while jugando:
        #Procesar eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'salir'
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return 'menu'
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos_mouse = event.pos
                celda = obtener_celda_clickeada(pos_mouse)
                
                if celda is not None:
                    fila, columna = celda
                    estado_anterior = estado_tablero[fila][columna]
                    
                    #cambiar el estado de la celda clickeada
                    alternar_celda(estado_tablero, fila, columna)
                    
                    #verificar error (solo si se pinto, es decir si un 0 paso a 1
                    if estado_anterior == 0 and estado_tablero[fila][columna] == 1:
                        if detectar_error(estado_tablero, solucion, fila, columna):
                            #activar lag de 3 segundos
                            lag_activado = True
                            tiempo_fin_lag = time.time() + 3
                            
                            #esto era antes de agregar el sistema de lagg
                            #vidas -= 1
                            #print(f"Error! Vidas restantes: {vidas}")
                            
                            #if vidas <= 0:
                                #print("Juego terminado. Te quedaste sin vidas")
                                #resultado = mostrar_fin_del_juego(ventana, fuentes["titulo"],
                                                                  #fuentes["texto"])
                                #return resultado
                    
                    #verificar si el usuario termino (gano el juego)
                    if verificar_completado(estado_tablero, solucion):
                        tiempo_total = tiempo_total = time.time() - tiempo_inicio
                        print(f"Ganaste! Felicidades. Tu tiempo fue de: {tiempo_total:.2f} segundos")
                        
                        accion, nombre = mostrar_victoria(ventana, fuentes['titulo'],
                                                     fuentes['texto'], tiempo_total, ruta_nonograma)
                        print(f"{nombre} agregado al ranking!")
                        return accion   
        
        #Actualizar
        tiempo_actual = time.time() - tiempo_inicio
        
        #Restar vidas si el jugador cometio el error (y por ende se activo el lag)
        if lag_activado and time.time() >= tiempo_fin_lag:
            #restar vida
            vidas -= 1
            lag_activado = False
            print(f"Termino el lag. Vidas restantes: {vidas}")
            
            #verificar fin del juego
            if vidas <= 0:
                print("Juego terminado. Te quedaste sin vidas")
                resultado = mostrar_fin_del_juego(ventana, fuentes["titulo"],
                                                  fuentes["texto"])
                return resultado
        
        #Dibujar
        ventana.fill(color_blanco)
        dibujar_grilla(ventana, estado_tablero)
        dibujar_pistas(ventana, pistas_filas, pistas_columnas, fuentes['pistas'])
        dibujar_hud(ventana, vidas, tiempo_actual, fuentes['hud'])
        
        pygame.display.flip()
        reloj.tick(FPS)
    
    return 'menu'

def main():
    """
    Funcion principal del juego
    Muestra el menu, inicia un juego, muestra el ranking o sale del juego
    """
    
    pygame.init()
    pygame.mixer.init()
    
    ventana = pygame.display.set_mode((ventana_ancho, ventana_altura))#las dimensiones de la ventana
    pygame.display.set_caption("Nonograma") #el titulo de la ventana
    
    '''
    podria meter todo esto (la definicion de las fuentes) en un diccionario!!
    #crear fuente para las pistas y el menu
    #fuente del titulo
    fuente_titulo = pygame.font.Font(None, 75)#75 es el tamaño
    #fuente para el hud
    fuente_hud = pygame.font.Font(None, 30)
    #fuente del texto (general)
    fuente_texto = pygame.font.Font(None, 40)
    #fuente para las opciones
    fuente_opciones = pygame.font.Font(None, 50)
    #fuente para las pistas
    fuente_pistas = pygame.font.Font(None, 20)
    '''
    fuentes = {
        'titulo': pygame.font.Font(None, 75),
        'opciones': pygame.font.Font(None, 50),
        'texto': pygame.font.Font(None, 40),
        'pistas': pygame.font.Font(None, 20),
        'hud': pygame.font.Font(None, 30)
    }
    
    #cargar imagen de fondo para el menu
    imagen_fondo_menu = pygame.image.load("archivos/imagenes/fondomenu.jpg")
    imagen_fondo_menu = pygame.transform.scale(imagen_fondo_menu, (ventana_ancho, ventana_altura))
    
    #cargar musica de fondo
    pygame.mixer.music.load("archivos/sonidos/balatromainmenutheme.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)
    
    #estado inicial de la aplicacion
    estado = 'menu'
    
    #loop principal del programa
    ejecutando = True
    
    while ejecutando:
        #debugging (veo la pantalla en negro :/ )
        print(f"Estado actual: {estado}")
        if estado == 'menu':
            pygame.mixer.music.load("archivos/sonidos/balatromainmenutheme.mp3")
            pygame.mixer.music.play()
            accion = mostrar_menu(ventana, fuentes['titulo'], fuentes['opciones'], imagen_fondo_menu)
            #debugging (veo la pantalla ne negro :/ )
            print(f"Accion recibida: {accion}")
            
            if accion == 'jugar':
                estado = 'jugando'
                
            elif accion == 'ver ranking':
                pygame.mixer.music.pause
                pygame.mixer.music.play
                mostrar_ranking(ventana, fuentes['titulo'], fuentes['texto'], imagen_fondo_menu)
                
            elif accion == 'salir':
                ejecutando = False
                
        elif estado == 'jugando':
            resultado = iniciar_partida(ventana, fuentes)
            
            if resultado == 'menu':
                estado = 'menu'

            elif resultado == 'salir':
                ejecutando = False
    
    #cerrar pygame(esto si el usuario sale)
    pygame.quit()
    sys.exit()
    
if __name__ == "__main__":
    main()

    
    
'''
    #cargar los datos del juego:
    #esto es temporal, luego va a haber mas dibujos
    #usar la nueva ruta a los nonogramas
    ruta_nonograma = obtener_nonograma_aleatorio()
    print(f"Nonograma seleccionado: {ruta_nonograma}")
    solucion = cargar_solucion(ruta_nonograma)
    
    #generar las pistas
    pistas = generar_todas_las_pistas(solucion)
    pistas_filas = pistas['filas']
    pistas_columnas = pistas['columnas']
    
    #crear tablero vacio
    estado_tablero = crear_tablero_vacio()
    
    #variables del juego:
    vidas = 3
    tiempo_inicio = time.time()
    juego_en_ejecucion = True
    juego_ganado = False
    
    #GAME LOOP!!
    while juego_en_ejecucion:
        
        #procesar los eventos
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                juego_en_ejecucion = False
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    juego_en_ejecucion = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                #obtener posicion del click
                pos_mouse = event.pos
                celda = obtener_celda_clickeada(pos_mouse)
                
                if celda is not None:
                    fila, columna = celda
                    
                    #verificar estado anterior para ver si se pintó
                    estado_anterior = estado_tablero[fila][columna]
                    
                    #cambiar el estado de la celda
                    alternar_celda(estado_tablero, fila, columna)
                    
                    #verificar error al pintar (es decir si la celda paso de 0 a 1)
                    if estado_anterior == 0 and estado_tablero[fila][columna] == 1:
                        if detectar_error(estado_tablero, solucion, fila, columna):
                            vidas -= 1
                            print(f"Error. Vidas restantes: {vidas}")
                            
                            #tengo que agregar el lag luego
                            
                            if vidas <= 0:
                                print("Juego terminado. Usted se quedo sin vidas...")
                                juego_en_ejecucion = False #cambiar esto luego, agregar vuelta al menu
                                
                    #verificar que el usuario gano
                    if verificar_completado(estado_tablero, solucion):
                        tiempo_total = time.time() - tiempo_inicio
                        print(f"Ganaste! Felicidades. Tu tiempo fue de: {tiempo_total:.2f} segundos")
                        juego_ganado = True
                        juego_en_ejecucion = False #cambiar luego, agregar espera o vuelta al menu
        
        #actualizar el tiempo
        tiempo_actual = time.time() - tiempo_inicio
        
        #dibujar el juego
        ventana.fill(color_blanco) #esto limpia la pantalla
        
        dibujar_grilla(ventana, estado_tablero)
        dibujar_pistas(ventana, pistas_filas, pistas_columnas, fuente_texto)
        dibujar_hud(ventana, vidas, tiempo_actual, fuente_hud)
        #falta dibujar las vidas y el tiempo
        
        pygame.display.flip() #actualizar la pantalla
        reloj.tick(FPS) #controlar los fps
        
    # Fin del juego
    if juego_ganado:
        print("Felicidades ! Completaste el nonograma")
        
        #guardar jugador en ranking.
    pygame.quit()
    sys.exit()
    '''
'''
# 1) Inicializar Pygame
pygame.init()

# Limitar fps (lei que era buena practica)
FPS = pygame.time.Clock()
FPS.tick(60)

# Colores predefinidos
color_negro = pygame.Color(0, 0, 0)         #Negro
color_blanco = pygame.Color(255, 255, 255)  #Blanco
color_rojo = pygame.Color(255, 0, 0)        #Rojo
color_azul = pygame.Color(0,0,255)          #Azul

# Informacion de pantalla
ventana_ancho = 960
ventana_altura = 720
ventana = pygame.display.set_mode((ventana_ancho, ventana_altura))
ventana.fill(color_blanco)
pygame.display.set_caption("Nonograma")
reloj = pygame.time.Clock()

# Valores estaticos
solucion = "" # Valor1
pistas_filas = "" # Valor2
pistas_columnas = "" # Valor3
posiciones_celdas = "" # Valor4

# Valores dinámicos
estado_juego = "" # Valor5
tiempo_transcurrido = 0 # Valor6
vidas = 3 # Valor7

juego_en_ejecucion = True

# 2) Bucle principal
while juego_en_ejecucion:
    
    # Eventos
    # Salir del juego
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            juego_en_ejecucion = False
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                juego_en_ejecucion = False
                sys.exit()
    
    # Logica de la estructura visual del nonograma
    
    # Dibujar la grilla
    for fila in range(filas):
        for columna in range(columnas):
            # Calcular posicion de cada celda dibujada
            x = margen + (columna * tamaño_celda)
            y = margen + (fila * tamaño_celda)
            # Dibujar la celda
            celdas = pygame.Rect(x, y, tamaño_celda, tamaño_celda)
            # Dibujar el relleno de la celda (blanco al inicio)
            pygame.draw.rect(ventana, color_blanco, celdas)
            # Dibujar el borde
            pygame.draw.rect(ventana, color_negro, celdas, 1)
            
    # Dibujar las lineas verticales que hay cada 5 celdas
    for i in range(0, columnas + 1, 5):
        # La posicion de la linea vertical
        linea_vertical = margen + (i * tamaño_celda)
        inicio = (linea_vertical, margen)
        fin = (linea_vertical, margen + (filas * tamaño_celda))
        pygame.draw.line(ventana, color_negro, inicio, fin, 3)
        
    # Dibujar las lineas horizontales que hay cada 5 celdas
    for i in range(0, filas + 1, 5):
        # Posicion de la  linea horizontal
        linea_horizontal = margen + (i * tamaño_celda)
        inicio = (margen, linea_horizontal)
        fin = (margen + (columnas * tamaño_celda), linea_horizontal)
        pygame.draw.line(ventana, color_negro, inicio, fin, 3)
            
    # Cuadrado externo (puramente visual)
    #cuadrado_externo_ancho  = (ventana_ancho - 40)
    #cuadrado_externo_altura = (ventana_altura - 60)
    #cuadrado_externo = pygame.draw.rect(ventana,
                                        #color_azul,
                                        #((20, 20), (cuadrado_externo_ancho, cuadrado_externo_altura)),
                                        #1)
    # 6 rectangulos "grandes" x 6 rectangulos "grandes"
    # (cada rectangulo esta compuesto de 5x5 rectangulos "chicos")
    #rectangulos_grandes
    #cuadrado_chico_altura = 20
    #cuadrado_chico_ancho = 20
    #rect_x = (ventana_altura - ventana_ancho) // 2
    #rect_y = (ventana_altura - ventana_ancho) // 2
    #my_rect = pygame.draw.rect(ventana,color_negro,(rect_x, rect_y, cuadrado_chico_ancho, cuadrado_chico_altura))
    #pygame.surface()
                
    pygame.display.flip()
    reloj.tick(60)
'''