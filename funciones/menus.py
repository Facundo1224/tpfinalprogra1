import pygame, os
from .constantes import *
from .auxiliares import *

def mostrar_menu(ventana, fuente_titulo, fuente_opciones, imagen_fondo):
    """
    Muestar el menu principal
    """
    #Fondo
    #Hasta que consiga una imagen., el fondo va a ser color blanco
    if imagen_fondo:
        ventana.blit(imagen_fondo, (0, 0))
    else:
        ventana.fill(color_blanco)
    
    #Titulo
    titulo = fuente_titulo.render("Nonograma!", True, color_negro)
    titulo_rect = titulo.get_rect(center = (ventana_ancho // 2, 150))
    ventana.blit(titulo, titulo_rect)
    
    #Opciones del menu
    #opciones = [
        #("Jugar", 1),
        #("Ver ranking", 2),
        #("Salir", 3)
    #]
    
    #Opcion 1: Jugar
    texto_jugar = fuente_opciones.render("Jugar", True, color_negro)
    rect_jugar = texto_jugar.get_rect(center = (ventana_ancho // 2, 300))
    #metodo inflate: agranda la hitbox para que sea mas grande que el texto. los parametros
    #son los pixeles extra de la hitbox. ej= inflate(40, 40) hace que la hitbox del texto sea
    #40 pixeles de ancho y alto mas grandes
    pygame.draw.rect(ventana, (200, 200, 200), rect_jugar.inflate(40, 40), 2)
    ventana.blit(texto_jugar, rect_jugar)
    
    #Opcion 2: Ver ranking
    texto_ranking = fuente_opciones.render("Ver ranking", True, color_negro)
    rect_ranking = texto_ranking.get_rect(center = (ventana_ancho // 2, 400))
    pygame.draw.rect(ventana, (200,200,200), rect_ranking.inflate(40, 40), 2)
    ventana.blit(texto_ranking, rect_ranking)
    
    #Opcion 3: Salir
    texto_salir = fuente_opciones.render("Salir", True, color_negro)
    rect_salir = texto_salir.get_rect(center = (ventana_ancho // 2, 500))
    pygame.draw.rect(ventana, (200, 200, 200), rect_salir.inflate(40,40), 2)
    ventana.blit(texto_salir, rect_salir)
    
    pygame.display.flip()
    
    #Esperar que el usuario haga click?
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'salir'
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                
                #verificar en que boton hizo click el usuario
                if rect_jugar.inflate(40, 40).collidepoint(pos):
                    return 'jugar'
                elif rect_ranking.inflate(40, 40).collidepoint(pos):
                    return 'ver ranking'
                elif rect_salir.inflate(40, 40).collidepoint(pos):
                    return 'salir'
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return 'salir'
    
    return None
    
def mostrar_victoria(ventana, fuente_titulo, fuente_texto, tiempo, ruta_nonograma):
    """
    Muestra la pantalla de victoria (cuando el usuario gana)
    """
    #actualizamos la pantalla (esto borraria el cronograma, resetea la pantalla a color blanco)
    #ventana.fill(color_blanco)
    
    #parte 1: pedir el nombre para el raking
    #mostrar el titulo
    titulo = fuente_titulo.render("Victoria! ", True, color_verde)
    titulo_rect = titulo.get_rect(center = (ventana_ancho // 2, 200))
    
    #instrucciones para el usuario
    instruccion = fuente_texto.render("Ingresa tu nombre: ", True, color_negro)
    instruccion_rect = instruccion.get_rect(center = (ventana_ancho // 2, 300))
    
    #variables para el input:
    nombre = ""
    ingresando_nombre = True
    
    while ingresando_nombre:
        # dibujar pantalla para el input
        ventana.fill(color_blanco)
        ventana.blit(titulo, titulo_rect)
        ventana.blit(instruccion, instruccion_rect)
        
        # dibujar el nombre siendo escrito
        texto_nombre = fuente_titulo.render(nombre + "|", True, color_negro)
        nombre_rect = texto_nombre.get_rect(center = (ventana_ancho // 2, 400))
        ventana.blit(texto_nombre, nombre_rect)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                #si el usuario cierra el programa sin ingresar nombre, se agrega como anonimo
                nombre = "Nombre no ingresado"
                return 'salir', nombre
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    #return es el ENTER. esto confirmaria el nombre ingresado
                    #si el usuario apreta enter sin ingresar nombre, se agrega como anonimo
                    if nombre.strip() == "":
                        nombre = "Nombre no ingresado"
                    ingresando_nombre = False
                    
                elif event.key == pygame.K_BACKSPACE:
                    #borrar el ultimo caracter escrito si el usuario toca BORRAR (backspace)
                    nombre = nombre[:-1]
                    
                elif event.key == pygame.K_ESCAPE:
                    #si el usuario toca escape, se agrega como anonimo y se sale de la pantalla
                    #de pedir nombre
                    nombre = "Nombre no ingresado"
                    ingresando_nombre = False
                else:
                    if event.unicode.isprintable() and len(nombre) < 15:
                        nombre += event.unicode

        
        # cuadro alrededor del nombre
        pygame.draw.rect(ventana, color_negro, nombre_rect.inflate(40, 20), 2)
        ventana.blit(texto_nombre, nombre_rect)
        
        # instrucciones
        instrucciones = fuente_texto.render("ENTER para confirmar | ESC para omitir | Max. 15 caracteres",
                                            True,
                                            (100, 100, 100))
        instrucciones_rect = instrucciones.get_rect(center=(ventana_ancho // 2, 550))
        ventana.blit(instrucciones, instrucciones_rect)
        
        pygame.display.flip()
    
    #parte 2: guardar el nombre en el ranking
    nombre_dibujo = os.path.basename(ruta_nonograma).replace('.csv', '')
    posicion = agregar_al_ranking(nombre, tiempo, nombre_dibujo)
    
    #parte 3: mostrar resultados
    ventana.fill(color_blanco)
    
    #titulo!
    titulo = fuente_titulo.render("Victoria!", True, color_verde)
    titulo_rect = titulo.get_rect(center = (ventana_ancho // 2, 250))
    ventana.blit(titulo, titulo_rect)
    
    #mostrar el tiempo
    minutos = int(tiempo // 60)
    segundos = int(tiempo % 60)
    #if minutos != 0:
        #texto_tiempo = (f"Tiempo: {minutos}:{segundos} m")
    #else:
        #texto_tiempo = (f"Tiempo: {segundos} s")
    texto_tiempo = fuente_texto.render(f"Tiempo: {minutos}:{segundos} m", True, color_negro)
    tiempo_rect = texto_tiempo.get_rect(center = (ventana_ancho // 2, 350))
    ventana.blit(texto_tiempo, tiempo_rect)
    
    #mostrar posicion en el ranking
    if posicion is not None: #solo si aparece en el top 10
        texto_ranking = fuente_texto.render(f"Estas en el puesto {posicion} del ranking!",
                                            True, (200, 150, 0))
        ranking_rect = texto_ranking.get_rect(center = (ventana_ancho // 2, 450))
        ventana.blit(texto_ranking, ranking_rect)
        y_volveralmenu = 500
    else:
        y_volveralmenu = 450
    
    #mostrar instrucciones (opciones a partir de este menu)
    texto_volveralmenu = fuente_texto.render("Presiona ESPACIO para volver al menu o ESC para salir",
                                             True, color_negro)
    volveralmenu_rect = texto_volveralmenu.get_rect(center = (ventana_ancho // 2, y_volveralmenu))
    ventana.blit(texto_volveralmenu, volveralmenu_rect)
    
    pygame.display.flip()
    
    #esperar que el usuario presione una tecla
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'salir', None
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return 'menu', None
                elif event.key == pygame.K_ESCAPE:
                    return 'salir', None
    return ('menu', nombre)

def mostrar_fin_del_juego(ventana, fuente_titulo, fuente_texto):
    """
    Muestra la pantalal del final del juego
    """
    #mostrar el titulo
    titulo = fuente_titulo.render("Fin del juego...", True, color_rojo)
    titulo_rect = titulo.get_rect(center = (ventana_ancho // 2, 250))
    ventana.blit(titulo, titulo_rect)
    
    #mensaje
    texto_mensaje = fuente_texto.render("Te quedaste sin vidas :( ", True, color_negro)
    mensaje_rect = texto_mensaje.get_rect(center = (ventana_ancho // 2, 350))
    ventana.blit(texto_mensaje, mensaje_rect)
    
    #mostrar instrucciones (opciones a partir de este menu)
    texto_volveralmenu = fuente_texto.render("""Presiona ESPACIO para volver al menu o
                                             ESC para salir del juego""",
                                             True, color_negro)
    
    volveralmenu_rect = texto_volveralmenu.get_rect(center = (ventana_ancho // 2, 450))
    ventana.blit(texto_volveralmenu, volveralmenu_rect)
    
    pygame.display.flip()
    
    #esperar que el usuario presione una tecla
    #quizas podria poner esto en una funcion aparte
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'salir'
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return 'menu'
                elif event.key == pygame.K_ESCAPE:
                    return 'salir'
    return 'menu'
    
def mostrar_ranking(ventana, fuente_titulo, fuente_texto, imagen_fondo):
    """
    Muestra el ranking
    """
    #Fondo
    if imagen_fondo:
        ventana.blit(imagen_fondo, (0, 0))
    else:
        ventana.fill(color_blanco)
    
    #Titulo
    titulo = fuente_titulo.render("Ranking!", True, color_negro)
    titulo_rect = titulo.get_rect(center = (ventana_ancho // 2, 100))
    ventana.blit(titulo, titulo_rect)    
    
    #Cargar el ranking
    ranking = cargar_ranking()
    ranking = ordenar_ranking_por_tiempo(ranking)
    
    #Coordenadas iniciales del ranking
    y = 150
    espaciado = 25
    x = 100
    
    
    #Encabezado del ranking
    encabezado = fuente_texto.render("POS       NOMBRE                   TIEMPO         NONOGRAMA",
                                     True, color_negro)
    ventana.blit(encabezado, (x, y))
    y += 40
    
    pygame.draw.line(ventana, color_negro, (x, y), (x + 700, y), 2)
    y += 20
    
    # Mostrar top 10
    for i, jugador in enumerate(ranking[:10], start=1):
        minutos = int(jugador['tiempo'] // 60)
        segundos = int(jugador['tiempo'] % 60)
        tiempo = f"{minutos:02}:{segundos:02}"
        texto = f"{i}       {jugador['nombre']}        {tiempo}   {jugador['dibujo']}"
        render = fuente_texto.render(texto, True, color_negro)
        ventana.blit(render, (x, y))
        y += espaciado
    #mostrar instrucciones (opciones a partir de este menu)
    texto_volveralmenu = fuente_texto.render(
    "Presiona ESPACIO para volver al menu o ESC para salir del juego",
                                             True, color_negro)
    rect_volveralmenu = texto_volveralmenu.get_rect(center = (ventana_ancho // 2, 600))
    ventana.blit(texto_volveralmenu, rect_volveralmenu)

    
    pygame.display.flip()
    
    #Esperar que el usuario haga algo
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'salir'
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return 'menu'
                elif event.key == pygame.K_ESCAPE:
                    return 'salir'
    return 'menu'