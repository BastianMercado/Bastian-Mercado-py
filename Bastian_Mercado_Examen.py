# ==========================================
# GIMNASIO FITPASS - EVALUACIÓN TRANSVERSAL
# ==========================================


# --- 1. FUNCIONES GENERALES Y DE MENÚ ---

def leer_opcion():
    """Lee y valida la opción del menú principal."""
    while True:
        opcion = input("Ingrese opción: ")

        if opcion.isdigit() and 1 <= int(opcion) <= 6:
            return int(opcion)

        print("Debe seleccionar una opción válida")


# --- 2. FUNCIONES DE LAS OPCIONES DEL MENÚ ---

# Opción 1
def cupos_tipo(tipo, planes, inscripciones):
    tipo = tipo.strip().lower()

    total_cupos = sum(
        inscripciones[codigo][1]
        for codigo, datos_plan in planes.items()
        if datos_plan[1].lower() == tipo
    )

    print(f"El total de cupos disponibles es: {total_cupos}")


# Opción 2
def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultados = [
        f"'{datos_plan[0]}--{codigo}'"
        for codigo, datos_plan in planes.items()
        if p_min <= inscripciones[codigo][0] <= p_max
        and inscripciones[codigo][1] > 0
    ]

    resultados.sort()

    if len(resultados) > 0:
        print(f"Los planes encontrados son: [{', '.join(resultados)}]")
    else:
        print("No hay planes en ese rango de precios.")


# Opción 3
def buscar_codigo(codigo, planes):
    codigo_buscar = codigo.strip().upper()

    return any(
        cod.upper() == codigo_buscar
        for cod in planes
    )


def obtener_codigo_real(codigo, diccionario):
    codigo_buscar = codigo.strip().upper()

    for cod in diccionario:
        if cod.upper() == codigo_buscar:
            return cod

    return None


def actualizar_precio(codigo, nuevo_precio, inscripciones, planes):
    if not buscar_codigo(codigo, planes):
        return False

    codigo_real = obtener_codigo_real(codigo, inscripciones)

    if codigo_real is None:
        return False

    inscripciones[codigo_real][0] = nuevo_precio
    return True


# Opción 4 - Funciones de Validación Independientes

def validar_codigo(codigo, planes):
    codigo = codigo.strip()

    if codigo == "":
        return False

    return not buscar_codigo(codigo, planes)


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    tipos_validos = ('mensual', 'trimestral', 'anual')
    return tipo.strip().lower() in tipos_validos


def validar_duracion(duracion):
    return duracion.isdigit() and int(duracion) > 0


def validar_s_n(valor):
    return valor.strip().lower() == 's' or valor.strip().lower() == 'n'


def validar_horario(horario):
    return horario.strip() != ""


def validar_precio(precio):
    return precio.isdigit() and int(precio) > 0


def validar_cupos(cupos):
    return cupos.isdigit() and int(cupos) >= 0


def agregar_plan(
    codigo,
    nombre,
    tipo,
    duracion,
    acceso_piscina,
    incluye_clases,
    horario,
    precio,
    cupos,
    planes,
    inscripciones
):
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, planes):
        return False

    planes[codigo] = [
        nombre.strip(),
        tipo.strip().lower(),
        int(duracion),
        acceso_piscina.strip().lower() == 's',
        incluye_clases.strip().lower() == 's',
        horario.strip()
    ]

    inscripciones[codigo] = [
        int(precio),
        int(cupos)
    ]

    return True


# Opción 5
def eliminar_plan(codigo, planes, inscripciones):
    codigo_real = obtener_codigo_real(codigo, planes)

    if codigo_real is None:
        return False

    planes.pop(codigo_real)
    inscripciones.pop(codigo_real)

    return True


# --- 3. PROGRAMA PRINCIPAL ---

def main():

    # Diccionarios iniciales
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
    }

    inscripciones = {
        'F001': [14990, 20],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15]
    }

    salir = False

    while not salir:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("====================================")

        opcion = leer_opcion()
        print()

        if opcion == 1:
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo, planes, inscripciones)

        elif opcion == 2:
            datos_validos = False

            while not datos_validos:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))

                    if p_min >= 0 and p_max >= p_min:
                        datos_validos = True
                    else:
                        print(
                            "Debe ingresar valores enteros válidos "
                            "(mínimo >= 0, máximo >= mínimo)."
                        )

                except ValueError:
                    print("Debe ingresar valores enteros")

            busqueda_precio(
                p_min,
                p_max,
                planes,
                inscripciones
            )

        elif opcion == 3:
            continuar = True

            while continuar:
                codigo = input("Ingrese código del plan: ")

                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))

                    if nuevo_precio <= 0:
                        print("El precio debe ser un número entero positivo.")

                    elif actualizar_precio(
                        codigo,
                        nuevo_precio,
                        inscripciones,
                        planes
                    ):
                        print("Precio actualizado")

                    else:
                        print("El código no existe")

                except ValueError:
                    print("El precio debe ser un número entero.")

                resp = input(
                    "¿Desea actualizar otro precio (s/n)?: "
                ).strip().lower()

                continuar = resp == 's'

        elif opcion == 4:
            codigo = input("Ingrese código del plan: ")

            if not validar_codigo(codigo, planes):
                print("Error: Código inválido o ya existe.")
                continue

            nombre = input("Ingrese nombre del plan: ")

            if not validar_nombre(nombre):
                print("Error: El nombre no puede estar vacío.")
                continue

            tipo = input(
                "Ingrese tipo (mensual/trimestral/anual): "
            )

            if not validar_tipo(tipo):
                print("Error: Tipo de plan no válido.")
                continue

            duracion = input("Ingrese duración (meses): ")

            if not validar_duracion(duracion):
                print(
                    "Error: La duración debe ser un número "
                    "entero mayor a cero."
                )
                continue

            acceso = input(
                "¿Incluye acceso a piscina? (s/n): "
            )

            if not validar_s_n(acceso):
                print("Error: Debe ingresar 's' o 'n'.")
                continue

            clases = input(
                "¿Incluye clases grupales? (s/n): "
            )

            if not validar_s_n(clases):
                print("Error: Debe ingresar 's' o 'n'.")
                continue

            horario = input("Ingrese horario: ")

            if not validar_horario(horario):
                print("Error: El horario no puede estar vacío.")
                continue

            precio = input("Ingrese precio: ")

            if not validar_precio(precio):
                print(
                    "Error: El precio debe ser un número "
                    "entero mayor a cero."
                )
                continue

            cupos = input("Ingrese cupos: ")

            if not validar_cupos(cupos):
                print(
                    "Error: Los cupos deben ser un número entero "
                    "mayor o igual a cero."
                )
                continue

            agregado = agregar_plan(
                codigo,
                nombre,
                tipo,
                duracion,
                acceso,
                clases,
                horario,
                precio,
                cupos,
                planes,
                inscripciones
            )

            if agregado:
                print("Plan agregado")
            else:
                print("El código ya existe")

        elif opcion == 5:
            codigo = input(
                "Ingrese código del plan a eliminar: "
            )

            eliminado = eliminar_plan(
                codigo,
                planes,
                inscripciones
            )

            if eliminado:
                print("Plan eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            salir = True


# Ejecutamos el programa principal
if __name__ == "__main__":
    main()
