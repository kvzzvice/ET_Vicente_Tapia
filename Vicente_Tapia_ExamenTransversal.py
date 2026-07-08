#Menu Principal
def leer_opcion():  
    while True:
            print("========== MENÚ PRINCIPAL ==========")
            print("1. Cupos por tipo de plan")
            print("2. Búsqueda de planes por rango de precio")
            print("3. Actualizar precio de plan")
            print("4. Agregar plan")
            print("5. Eliminar plan")
            print("6. Salir")
            print("=====================================")
            opcion = int(input("Ingrese una opcíón:  "))
            if opcion == 1:
                tipo = input("Ingrese tipo de plan a consultar (por ejemplo: mensual, trimestral o anual):   ").lower().strip()
                total = consultar_cupos_por_tipo(tipo, planes, inscripciones)
                print(f"El total de cupos disponibles es {total} ")
            elif opcion == 2:
                try:
                    precio_min = int(input("Ingresa el precio minimo:  "))
                    precio_max = int(input("Ingresa el precio maximo:  "))
                    resultados = buscar_planes_por_precio(precio_min,precio_max, planes, inscripciones)
                    print(f"Los planes encontrados son: {resultados}")
                except ValueError:
                    print("Debe ingresar valores enteros.")
            elif opcion == 3:
                while True:
                    cod = input("Ingrese el codigo del plan:  ").lower().strip()
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio:  "))
                        if nuevo_precio <= 0:
                            print("El precio debe ser un valor superior a 0:  ")
                            continue
                    except ValueError:
                        print("Debe ingresar valores enteros positivos.")
                    continue
            else:
                print("Ingresa una opción valida:")


#Diccionarios planes
planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}
#Diccionario incripciones
inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
    
}

def  buscar_codigo(codigo, d_planes):
    for clave in d_planes:
        if clave in d_planes:
            if clave.lower() == codigo.lower():
                return clave
            return False
        
#OP 1
def  consultar_cupos_por_tipo(tipo_plan, d_planes, d_inscripciones):
    total_cupos = 0
    for clave, datos in d_planes.items():
        if datos[1].lower() == tipo_plan.lower():
            total_cupos += d_inscripciones[clave][1]
    return total_cupos

#OP 2
def buscar_planes_por_precio(precio_min, precio_max, d_planes, d_inscripciones):
    encontrados = []
    for clave, datos_insc in d_inscripciones.items():
        precio = datos_insc[0]
        if precio_min <= precio <= precio_max:
            nombre_plan = d_planes[clave][0]
            encontrados.append(f"{nombre_plan} {clave}")
    return encontrados

#OP 3 ACTUALIZAR PRECIO
def actualizar_precio(codigo, nuevo_precio, d_planes, d_inscripciones):
    clave_exacta = buscar_codigo(codigo, d_planes)
    if clave_exacta:
        d_inscripciones[clave_exacta][0] = nuevo_precio
        return True
    return False


#OPCION 4 agregar plan

def validar_codigo(codigo, d_planes):
    if not codigo or codigo.strip() == "":
        return False
    if buscar_codigo(codigo, d_planes) is not False:
        return False
    return True





#Programa

opcion_ingresada = leer_opcion()



    
