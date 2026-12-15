"""Utilidades compartidas por la capa de presentación (entradas y salidas)."""
from prettytable import PrettyTable

ANCHO_MAXIMO_COLUMNA = 40


# ------------------------------------------------------------------ entradas
def pedir_entero(mensaje, minimo=None, maximo=None):
    """Pide un entero y repite la pregunta hasta que sea válido y esté en rango."""
    while True:
        texto = input(mensaje).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("Entrada inválida: ingrese un número entero.")
            continue
        if (minimo is not None and valor < minimo) or (maximo is not None and valor > maximo):
            print(f"El valor debe estar entre {minimo} y {maximo}.")
            continue
        return valor


def pedir_texto(mensaje):
    """Pide un texto que no puede quedar vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo no puede quedar vacío.")


def pedir_email(mensaje):
    """Pide un texto con formato básico de email (algo@dominio.ext)."""
    while True:
        email = pedir_texto(mensaje)
        usuario, _, dominio = email.partition("@")
        if usuario and "." in dominio and not dominio.startswith(".") and not dominio.endswith("."):
            return email
        print("Email inválido. Ejemplo: nombre@dominio.com")


def pedir_booleano(mensaje):
    """Pide s/n y devuelve True o False."""
    while True:
        texto = input(mensaje).strip().lower()
        if texto in ("s", "si", "sí"):
            return True
        if texto in ("n", "no"):
            return False
        print("Responda con 's' o 'n'.")


# ------------------------------------------------------------------- salidas
def mostrar_tabla(columnas, filas, titulo, limite=None):
    """Muestra una tabla PrettyTable. Si hay límite, muestra solo las primeras filas."""
    total = len(filas)
    if not filas:
        print(f"\n{titulo}: no hay datos para mostrar.")
        return
    tabla = PrettyTable()
    tabla.field_names = columnas
    tabla.align = "l"
    tabla.max_width = ANCHO_MAXIMO_COLUMNA
    for fila in filas[:limite]:
        tabla.add_row(fila)
    print(f"\n{titulo}")
    print(tabla)
    if limite is not None and total > limite:
        print(f"Mostrando {limite} de {total} registros.")


def mostrar_objeto(objeto, sangria=0):
    """Muestra un objeto campo por campo; soporta objetos anidados (address, company)."""
    espacio = "  " * sangria
    if isinstance(objeto, dict):
        for clave, valor in objeto.items():
            if isinstance(valor, dict):
                print(f"{espacio}{clave}:")
                mostrar_objeto(valor, sangria + 1)
            else:
                print(f"{espacio}{clave}: {valor}")
    else:
        print(f"{espacio}{objeto}")


def mostrar_error(codigo, detalle):
    """Informa un error de conexión (codigo None) o un código HTTP fuera de 2xx."""
    if codigo is None:
        print(f"[ERROR] No fue posible conectar con la API: {detalle}")
    else:
        print(f"[ERROR] La API respondió con el código HTTP {codigo}.")


def mostrar_resultado(accion, codigo, datos):
    """Informa una operación exitosa y muestra lo que respondió la API."""
    print(f"[OK] Registro {accion} (HTTP {codigo}). Respuesta de la API:")
    mostrar_objeto(datos, 1)
