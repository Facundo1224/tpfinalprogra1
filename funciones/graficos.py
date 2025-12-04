"""
Funciones 'visuales' (con PyGame)
"""
import pygame
from .constantes import *

def dibujar_grilla(ventana, estado_tablero):
    """
    Dibuja la grilla del nonograma
    """
    margen_celda = 3
    
    # Dibujar las celdas 
    for fila in range(filas):
        for columna in range(columnas):
            x = margen_x + (columna * tamaño_celda)
            y = margen_y + (fila * tamaño_celda)
            celda = pygame.Rect(x, y, tamaño_celda, tamaño_celda)
            
            #el color del rectangulo depende de si esta 'apagado' o 'encendido'
            #encendido (pintado) es negro, apagado (sin pintar) es blanco
            if estado_tablero[fila][columna] == 1:
                #dibujar celda pintada respetando el margen interno
                celda_pintada = pygame.Rect(x + margen_celda, y + margen_celda,
                                            tamaño_celda - (2 * margen_celda),
                                            tamaño_celda - (2 * margen_celda))
                pygame.draw.rect(ventana, color_negro, celda_pintada)
            else:
                #celda vacia, dibujar fondo blanco
                pygame.draw.rect(ventana, color_blanco, celda)
            #borde de la celda (esto tiene que estar siempre)
            pygame.draw.rect(ventana, color_negro, celda, 1)
            
    # Dibujar las lineas gruesas que hay cada 5 celdas ( eleccion de diseño )
    # linea vertical:
    for i in range(0, columnas + 1, 5):
        vert_linea = margen_x + (i * tamaño_celda)
        pygame.draw.line(ventana, color_negro, (vert_linea, margen_y),
                         (vert_linea, margen_y + filas * tamaño_celda), 3)
    # linea horizontal:
    for i in range(0, filas + 1, 5):
        hori_linea = margen_y + (i * tamaño_celda)
        pygame.draw.line(ventana, color_negro, (margen_x, hori_linea),
                         (margen_x + columnas * tamaño_celda, hori_linea), 3)
        
def obtener_celda_clickeada(mouse_pos):
    """
    Determina en que celda del tablero se hizo click
    """
    #obtener la posicion del mouse y asignarlas a las coordenadas x e y
    mouse_x, mouse_y = mouse_pos
    #verificar que este adentro de la grilla (comparando con el margen)
    if mouse_x < margen_x or mouse_x > margen_x + (columnas * tamaño_celda):
        return None
    if mouse_y < margen_y or mouse_y > margen_y + (columnas * tamaño_celda):
        return None
    #calcular fila y columna del click
    columna = (mouse_x - margen_x) // tamaño_celda #division entera porque los pixeles dan decimales
    fila = (mouse_y - margen_y) // tamaño_celda
    
    return (fila, columna)

def dibujar_pistas(ventana, pistas_filas, pistas_columnas, fuente):
    '''
    Dibuja las pistas en los bordes de la grilla
    Algoritmo mental:
    Para cada fila/columna:
    Obtener las pistas de esa fila/columna (del diccionario que retorna la func, 'filas' o 'columnas')
    Posicion de las pistas: fuera de la grilla
    Posicion x: alineado a la derecha/hacia abajo contra el margen
    Posicion y: centrado en la fila
    Escribir el numero en pantalla
    '''
    contador = 0
    for pista_fila in pistas_filas:
        posicion_y = margen_y + (contador * tamaño_celda) + (tamaño_celda // 2)
        posicion_x = margen_x - 10
        #recorrer las pistas
        for numero in pista_fila:
            #renderizar el numero
            texto = fuente.render(str(numero), True, color_negro)
            ancho_texto = texto.get_width()
            alto_texto = texto.get_height()
            #calcular posicion de la pista (el numero individual seria)
            x_numero = posicion_x - ancho_texto
            y_numero = posicion_y - (alto_texto // 2)
            #dibujar el texto (la pista)
            ventana.blit(texto, (x_numero, y_numero))
            #mover la posicion x actual para el siguiente numero
            posicion_x = x_numero - 5
        contador += 1
    
    contador = 0
    for pista_columna in pistas_columnas:
        posicion_x = margen_x + (contador * tamaño_celda) + (tamaño_celda // 2)
        posicion_y = margen_y - 10
        for numero in pista_columna:
            #renderizar el numero
            texto = fuente.render(str(numero), True, color_negro)
            ancho_texto = texto.get_width()
            alto_texto = texto.get_height()
            #calcular posicion de la pista (el numero individual)
            x_numero = posicion_x - (ancho_texto // 2)
            y_numero = posicion_y - alto_texto
            #dibujar el texto (la pista)
            ventana.blit(texto, (x_numero, y_numero))
            #mover la posicion x actual para el siguiente numero
            posicion_y = y_numero - 5
        contador += 1
            
def dibujar_hud(ventana, vidas, tiempo, fuente):
    """
    Dibuja el hud (la interfaz que ve el usuario)
    """
    #tiempo
    minutos = int(tiempo // 60)
    segundos = int(tiempo % 60)
    if minutos != 0:
        texto_tiempo = (f"Tiempo: {minutos}:{segundos} m")
    else:
        texto_tiempo = (f"Tiempo: {segundos} s")
    #vidas
    texto_vidas = (f"Vidas: {vidas}")
    #renderizar
    tiempo_renderizado = fuente.render(texto_tiempo, True, color_negro)
    vidas_renderizado = fuente.render(texto_vidas, True, color_negro)
    #posicionar el texto
    ventana.blit(tiempo_renderizado, (20,10))
    ventana.blit(vidas_renderizado, (ventana_ancho - 200, 10))
    
def mostrar_menu(ventana, fuente_titulo, fuente_opciones):
    """
    Muestra el menu principal del juego
    """
    titulo = fuente_titulo.render("Nonograma!", True, color_negro)
    titulo_rect = titulo.get_rect(center = (ventana_ancho // 2, 150))
    ventana.blit(titulo, titulo_rect)

    #opciones del menu
    opciones = [("Jugar", 1), ("Ver Ranking", 2), ("Salir", 3)]
    
    botones = []
    for opcion, pos_y in opciones:
        superficie_boton = fuente_opciones.render(opcion, True, color_negro)
        rect = superficie_boton.get_rect(center = (ventana_ancho // 2, pos_y))
        #dibujar un rectangulo alrededor del texto
        margen = 50
        boton_rect = pygame.Rect(rect.x - margen, rect.y -margen,
                                rect.width + 2 * margen,
                                rect.height + 2 * margen)
        pygame.draw.rect(ventana, (200, 200, 200), boton_rect, 2)
        ventana.blit(superficie_boton, rect)
        botones.append((boton_rect, opcion))
        
    pygame.display.flip()
    
    #esperar que el usuario haga click en una opcion
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'salir'
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                for rect, accion in botones:
                    if rect.collidepoint(pos):
                        return accion