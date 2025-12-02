"""
Funciones 'visuales' (con PyGame)
"""

import pygame

from .constantes import *

def dibujar_grilla(ventana, estado_tablero):
    """
    Dibuja la grilla del nonograma
    """
    #me falto agregar el espacio (margen) entre la celda y cuando la celda esta pintada
    #esto mejora la visibilidad
    #tambien tengo que cambiar el codigo del estado_tablero, porque estoy pintando un rectangulo
    #sobre el otro ahora, no cambiando el color del rectangulo original
    margen_celda = 3 #espacio interno de la celda
    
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
            
            '''
            #dibujar la celda (esto quedo obsoleto)
            pygame.draw.rect(ventana, color, celda)
            pygame.draw.rect(ventana, color_negro, celda, 1)
            '''
            
    # Dibujar las lineas gruesas que hay cada 5 celdas ( eleccion de diseño )
    # linea vertical:
    for i in range(0, columnas + 1, 5):
        #cada 5 celdas...
        #determinamos la posicion inicial de la linea
        #tiene que ser la misma que las celdas (osea, empezar luego del margen)
        #y tiene que ser el numero de la celda multiplicao por el tamaño
        #osea, si estoy en la celda 5 (tiene que haber uan linea gruesa)
        #esto va a ser el margen + 5 * tamaño celda (que seria 5 celdas)
        vert_linea = margen_x + (i * tamaño_celda) #posicion inicial de la linea
        '''
        pygame.draw.line()
        draw a straight line
        line(surface, color, start_pos, end_pos, width=1) -> Rect
        '''
        #le pasamos a la funcion draw line la posicion inicial (x, y) x siendo la variable definida
        #arriba y y siendo el margen (en la primer celda seria solo el margen horiz y el margen vert)
        #es decir, posicion inicial 1er celda = (50,50)
        
        #la posicion final es el mismo x (porque es una linea vertical)
        #entonces el x cambia solo segun la posicion de la celda, si 5, 10, o 15
        #y el y de la pos final es el margen sumado a la cantidad de filas multiplicadas por el
        #tamaño de la celda
        #es decir, si la linea empieza arriba de todo (posicion y, 50)
        #entonces termina en margen, sumado a la cantidad de filas (15) multiplicadas por el tamaño
        #de la celda (15xtamaño nos cubre todo el nonograma, y le sumamos el margen)
        #para no dibujar fuera de este
        #el ultimo argumento es el grosor
        pygame.draw.line(ventana, color_negro, (vert_linea, margen_y),
                         (vert_linea, margen_y + filas * tamaño_celda), 3)
    
    for i in range(0, filas + 1, 5):
        hori_linea = margen_y + (i * tamaño_celda)
        #como esta es la linea horizontal, ahora el X de la posicion inicial es el margen (se invierte
        #con respecto a la linea vertical) y el Y cambia segun la fila (devuelta, i * tamaño celda) 
        pygame.draw.line(ventana, color_negro, (margen_x, hori_linea),
        #para la posicion final, el X va a ser, como en el vert., el margen sumado a la cantidad
        #de columnas por el tamaño de la celda, y el Y va a seguir una logica similar.
        #(el margen, sumado a la fila multiplo de 5 por el tamaño de la celda)
        #ej: cuando dibuje la linea de la celda 10, esto seria 50 + (10*tamañocelda)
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
    '''
    #recordatorio desde logica_juego.py:
    #retorno las pistas como diccionarios para facil acceso
    #return{'filas': pistas_filas, 'columnas': pistas_columnas}
    '''
    Algoritmo mental:
    Para cada fila/columna:
    Obtener las pistas de esa fila/columna (del diccionario que retorna la func, 'filas' o 'columnas')
    Posicion de las pistas: fuera de la grilla
    Posicion x: alineado a la derecha/hacia abajo contra el margen
    Posicion y: centrado en la fila
    Escribir el numero en pantalla
    '''
    # funcion enumerate en python:
    #x = ('apple', 'banana', 'cherry')
    #y = enumerate(x)
    #print(list(y))
    #[(0, 'apple'), (1, 'banana'), (2, 'cherry')]
    
    #dibujar pistas de la fila!!
    for indice, pista_fila in enumerate(pistas_filas):
        #calcular posicion y:
        #seria el centro justo de la fila
        #tengo que calcular 1) el margen y 2) el tamaño de la celda, ademas de multiplicar el indice
        #para que recorra todas las celdas y 3) dividir el tamaño de la celda por 2 para conseguir
        #que se centre
        #entonces...
        posicion_y = margen_y + (indice * tamaño_celda) + (tamaño_celda // 2) #verificar que esto este bien
        
        #calcular posicion x:
        #lo que cambia es el y, el x es "siempre igual"
        #porque es solamente unos pixeles corridos desde el margen. entonces...
        posicion_x = margen_x - 10 #10 pixeles antes del margen
        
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
            posicion_x = x_numero - 5 #5 pixeles de separacion entre numero y numero? (verificar)

    #dibujar pistas de la columna!!
    for indice, pista_columna in enumerate(pistas_columnas):
        #calcular posicion x (centrada en la columna):
        #misma logica, tengo que usar el margen, tener en cuenta por que celda voy, y dividir por 2
        #el tamaño de la celda para que quede centrado el texto
        posicion_x = margen_x + (indice * tamaño_celda) + (tamaño_celda // 2) #verificar que esto este bien
        
        #la posicion y es justo antes del margen
        posicion_y = margen_y - 10 #10 pixeles antes que el margen igual que x
        
        #recorrer las pistas:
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
            posicion_y = y_numero - 5 #5 pixeles de separacion entre numero y numero? (verificar)
            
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
        rect = superficie_boton.get_rect(center=(ventana_ancho // 2, pos_y))
        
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