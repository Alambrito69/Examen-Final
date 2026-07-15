peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

def leer_opcion(opcion):
    while True:
        try:
            opcion = int(input("Ingrese una opción (1-6): "))
            if 1>=opcion<=6:
                return opcion
            print("ERROR!, Ingrese un número entre 1 y 6!!")
        except:
            print("ERROR!, Ingrese un número entero!!")

def cupos_genero(genero):
    genero = print("Ingrese el género de la pelicula: ").lower()
    if genero in peliculas[1]:
        pass

def busqueda_precio(p_min, p_max):
    pass



while True:
    mostrar_menu()
    opcion = input("Ingrese una opción (1-6): ")
    leer_opcion(opcion)
    if opcion==1:
        break
    elif opcion==2:
        pass
    elif opcion==3:
        pass
    elif opcion==4:
        pass
    elif opcion==5:
        pass
    elif opcion==6:
        print("Programa finalizado.")
        break
