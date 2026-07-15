peliculas = {}
cartelera = {}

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
            if opcion>=1 and opcion<=6:
                return opcion
            print("ERROR!, Ingrese un número entre 1 y 6!!")
        except:
            print("ERROR!, Ingrese un número entero!!")

def cupos_genero(genero):
    if genero in peliculas[1]:
        pass

def busqueda_precio(p_min, p_max):
    pass

def buscar_codigo(codigo):
    pass

def actualizar_precio(codigo, nuevo_precio):
    pass

def validar_codigo(codigo):
    if " " in codigo:
        return False
    return True
def validar_titulo(titulo):
    if " " in titulo:
        return False
    return True
def validar_genero(genero):
    if " " in genero:
        return False
    return True
def validar_duracion(duracion):
    try:
        if duracion<0:
           return False
        return True
    except:
        return False
def validar_clasificacion(clasificacion):
    if clasificacion=="A" or clasificacion=="B" or clasificacion=="C":
        return True
    return False
def validar_idioma(idioma):
    if " " in idioma:
        return False
    return True
def validar_3D():
    if es_3d=="s":
        return True
    elif es_3d=="n":
        return False
def validar_precio(precio):
    try:
        if precio<0:
           return False
        return True
    except:
        return False
def validar_cupos(cupos):
    try:
        if cupos<=0:
           return False
        return True
    except:
        return False

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    agregar_pelicula = {
        codigo, [titulo, genero, duracion, clasificacion, idioma, es_3d, precio,cupos]
    }
    peliculas.update(agregar_pelicula)


while True:
    mostrar_menu()
    opcion = int(input("Ingrese una opción (1-6): "))
    leer_opcion(opcion)
    if opcion==1:
        genero = print("Ingrese el género de la pelicula: ").lower()
        cupos_genero(genero)
    elif opcion==2:
        while True:
            try:
                precio_min = int(input("Ingrese un precio mínimo: "))
                precio_max = int(input("Ingrese un precio máximo: "))
                if precio_min>0 and precio_max>0:
                    break
                print("Ingrese un número mayor a 0!!")
            except:
                print("Ingrese solo números enteros!!")
    elif opcion==3:
        
        input("¿Desea actualizar otro precio (s/n)?: ") 
    elif opcion==4:
        while True:
            codigo = input("Ingrese código de película: ")
            validar_codigo(codigo)
            if codigo==True:
                break
            print("Codigo existente!")
        while True:
            titulo = input("Ingrese titulo: ")
            validar_titulo(titulo)
            if titulo==True:
                break
            print("No puede escribir un titulo en blanco!")
        while True:
            genero = input("Ingrese género: ")
            validar_genero(genero)
            if genero==True:
                break
            print("No puede dejar en blanco!")
        while True:
            duracion = input("Ingrese duración (minutos): ")
            validar_duracion(duracion)
            if duracion==True:
                break
            print("La duración no puede ser menor a 0!!")
        while True:
            clasificacion = input("Ingrese clasificación: ")
            validar_clasificacion(clasificacion)
            if clasificacion==True:
                break
            print("Solo aceptamos clasificacion A, B o C!!")
        while True:
            idioma = input("Ingrese idioma: ")
            validar_idioma(idioma)
            if idioma==True:
                break
            print("No puede dejar en blanco!")
        es_3d = input("¿Es 3D? (s/n):")
        validar_3D(es_3d)
        while True:
            precio = input("Ingrese precio: ")
            validar_precio(precio)
            if precio==True:
                break
            print("El precio no puede ser menor a 0!!")
        while True:
            cupos = input("Ingrese cupos: ")
            validar_cupos(cupos)
            if cupos==True:
                break
            print("El precio debe ser mayor o igual a 0!!")
    elif opcion==5:
        pelicula_a_eliminar = input("Ingrese el codigo de la peicula que desea eliminar: ")

    elif opcion==6:
        print("Programa finalizado.")
        break
