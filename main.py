import pygame, sys, random, time, os
from funciones.constantes import *
from funciones.graficos import *
from funciones.logica_juego import *
from funciones.menus import *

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
    error_guardado = None
    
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
                            error_guardado = (fila, columna)
                            #activar lag de 3 segundos
                            lag_activado = True
                            tiempo_fin_lag = time.time() + 3
                    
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
        
        #verificar si termino el lag
        if lag_activado and time.time() >= tiempo_fin_lag and error_guardado is not None:
            #obtener las coordenadas del error
            fila_error, columna_error = error_guardado
            #chequear si se corrigio el error
            if estado_tablero[fila_error][columna_error] == 1:
                #no se corrigio, restar vida
                vidas -= 1
                print(f"Termino el lag. Vidas restantes: {vidas}")
            else:
                #se corrigio el error
                print("Error corregido a tiempo")
            lag_activado = False
            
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
    pygame.mixer.music.play
    
    #estado inicial de la aplicacion
    estado = 'menu'
    
    #loop principal del programa
    ejecutando = True
    
    while ejecutando:
        #debugging
        print(f"Estado actual: {estado}")
        if estado == 'menu':
            pygame.mixer.music.load("archivos/sonidos/balatromainmenutheme.mp3")
            pygame.mixer.music.play()
            accion = mostrar_menu(ventana, fuentes['titulo'], fuentes['opciones'], imagen_fondo_menu)
            #debugging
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
    #cerrar pygame
    pygame.quit()
    sys.exit()
    
if __name__ == "__main__":
    main()