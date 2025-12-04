'''
Variables constantes para su uso en funciones (no usa PyGame)
'''
# Dimensiones de la ventana
ventana_ancho = 960
ventana_altura = 720

# Dimensiones de la grilla
filas = 15
columnas = 15

# Espacio reservado para pistas y hud
espacio_pistas_izq = 80
espacio_pistas_arriba = 80
espacio_hud_arriba = 50

# Tamaño de la celda
espacio_horizontal = ventana_ancho - (2 * espacio_pistas_izq)
espacio_vertical = ventana_altura - espacio_pistas_arriba - espacio_hud_arriba - 100
tamaño_celda = int(min(espacio_horizontal / columnas, espacio_vertical / filas))

# calcular margenes para centrar
ancho_total_grilla = columnas * tamaño_celda
altura_total_grilla = filas * tamaño_celda

#margenes (x e y)
margen_x = (ventana_ancho - ancho_total_grilla) // 2
margen_y = espacio_hud_arriba + ((ventana_altura - espacio_hud_arriba - altura_total_grilla) // 2)

# Limitar fps (lei que era buena practica)
FPS = 60

# Colores predefinidos
color_negro     =    (0,     0,      0)          #Negro
color_blanco    =    (255,   255,    255)        #Blanco
color_rojo      =    (255,   0,      0)          #Rojo
color_azul      =    (0,     0,      255)        #Azul
color_verde     =    (0,     200,    0)          #Verde