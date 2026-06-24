import argparse
import csv
import logging
import os
import shutil
import signal
import time
from datetime import datetime


# ==============================
# Constantes generales
# ==============================
VERSION = "1.0"
NOMBRE_SISTEMA = "Chatbot Soporte Tecnico Nivel 1"
SEPARADOR_CSV = ";"
ARCHIVO_SOLUCIONES = "soluciones.csv"
ARCHIVO_TICKETS = "tickets.csv"
ARCHIVO_LOG = "chatbot.log"

CARPETA_PROYECTO = os.path.dirname(os.path.abspath(__file__))
CARPETA_DATA = os.path.join(CARPETA_PROYECTO, "data")
CARPETA_LOGS = os.path.join(CARPETA_PROYECTO, "logs")
RUTA_SOLUCIONES = os.path.join(CARPETA_DATA, ARCHIVO_SOLUCIONES)
RUTA_TICKETS = os.path.join(CARPETA_DATA, ARCHIVO_TICKETS)
RUTA_LOG = os.path.join(CARPETA_LOGS, ARCHIVO_LOG)

# Estados principales de la conversacion.
ESTADO_INICIO = "INICIO"
ESTADO_SELECCIONAR_CATEGORIA = "SELECCIONAR_CATEGORIA"
ESTADO_SELECCIONAR_PROBLEMA = "SELECCIONAR_PROBLEMA"
ESTADO_MOSTRAR_SOLUCION = "MOSTRAR_SOLUCION"
ESTADO_CONFIRMAR_RESOLUCION = "CONFIRMAR_RESOLUCION"
ESTADO_SOLICITAR_DESCRIPCION = "SOLICITAR_DESCRIPCION"
ESTADO_CREAR_TICKET = "CREAR_TICKET"
ESTADO_FIN = "FIN"

CATEGORIAS = [
    "Internet",
    "Correo electronico",
    "Impresoras",
    "Contrasenas",
    "Acceso a sistemas",
]

CAMPO_SOLUCIONES = [
    "id_solucion",
    "categoria",
    "problema",
    "solucion",
    "prioridad_sugerida",
]

CAMPO_TICKETS = [
    "id_ticket",
    "fecha_creacion",
    "empleado",
    "categoria",
    "problema",
    "descripcion",
    "prioridad",
    "estado",
]

# Base de conocimientos inicial. Si data/soluciones.csv no existe, se crea con estos datos.
SOLUCIONES_INICIALES = [
    {
        "id_solucion": "1",
        "categoria": "Internet",
        "problema": "Sin conexion a internet",
        "solucion": "Verifique que el cable de red o la conexion Wi-Fi esten activos. Reinicie el equipo y compruebe si otros usuarios tienen conexion.",
        "prioridad_sugerida": "Media",
    },
    {
        "id_solucion": "2",
        "categoria": "Internet",
        "problema": "Conexion lenta",
        "solucion": "Cierre aplicaciones que consuman ancho de banda, reinicie la conexion Wi-Fi y pruebe acceder desde otro navegador.",
        "prioridad_sugerida": "Baja",
    },
    {
        "id_solucion": "3",
        "categoria": "Internet",
        "problema": "No accede a la VPN",
        "solucion": "Confirme que tiene conexion a internet, abra nuevamente el cliente VPN e ingrese sus credenciales corporativas.",
        "prioridad_sugerida": "Alta",
    },
    {
        "id_solucion": "4",
        "categoria": "Correo electronico",
        "problema": "No puede ingresar al correo",
        "solucion": "Verifique usuario y contrasena. Confirme que la cuenta no este bloqueada e intente restablecer la contrasena desde el portal interno.",
        "prioridad_sugerida": "Media",
    },
    {
        "id_solucion": "5",
        "categoria": "Correo electronico",
        "problema": "No recibe correos",
        "solucion": "Revise la carpeta de spam, confirme que el buzon no este lleno y actualice la bandeja de entrada.",
        "prioridad_sugerida": "Baja",
    },
    {
        "id_solucion": "6",
        "categoria": "Correo electronico",
        "problema": "No puede enviar correos",
        "solucion": "Revise la conexion a internet, verifique los destinatarios y confirme que no haya adjuntos demasiado grandes.",
        "prioridad_sugerida": "Media",
    },
    {
        "id_solucion": "7",
        "categoria": "Impresoras",
        "problema": "La impresora no imprime",
        "solucion": "Verifique que la impresora este encendida, tenga papel, tinta o toner, y aparezca seleccionada como impresora predeterminada.",
        "prioridad_sugerida": "Baja",
    },
    {
        "id_solucion": "8",
        "categoria": "Impresoras",
        "problema": "Documento trabado en cola de impresion",
        "solucion": "Cancele los documentos pendientes, reinicie la impresora y vuelva a enviar el archivo.",
        "prioridad_sugerida": "Baja",
    },
    {
        "id_solucion": "9",
        "categoria": "Impresoras",
        "problema": "La impresion sale con manchas",
        "solucion": "Ejecute la limpieza de cabezales desde el panel de impresion y verifique el nivel de toner o tinta.",
        "prioridad_sugerida": "Baja",
    },
    {
        "id_solucion": "10",
        "categoria": "Contrasenas",
        "problema": "Olvido de contrasena",
        "solucion": "Use el portal de autoservicio para restablecer la contrasena con su usuario corporativo y segundo factor de autenticacion.",
        "prioridad_sugerida": "Media",
    },
    {
        "id_solucion": "11",
        "categoria": "Contrasenas",
        "problema": "Cuenta bloqueada",
        "solucion": "Espere el tiempo de desbloqueo automatico o solicite al area de soporte la validacion de identidad para desbloquear la cuenta.",
        "prioridad_sugerida": "Media",
    },
    {
        "id_solucion": "12",
        "categoria": "Contrasenas",
        "problema": "Cambio preventivo de contrasena",
        "solucion": "Ingrese al portal corporativo, seleccione Seguridad y luego la opcion Cambiar contrasena.",
        "prioridad_sugerida": "Baja",
    },
    {
        "id_solucion": "13",
        "categoria": "Acceso a sistemas",
        "problema": "No puede ingresar al sistema interno",
        "solucion": "Confirme que usa el enlace correcto, cierre sesion, borre cache del navegador e intente nuevamente.",
        "prioridad_sugerida": "Alta",
    },
    {
        "id_solucion": "14",
        "categoria": "Acceso a sistemas",
        "problema": "No tiene permisos suficientes",
        "solucion": "Solicite a su responsable que apruebe el acceso mediante el formulario interno de permisos.",
        "prioridad_sugerida": "Media",
    },
    {
        "id_solucion": "15",
        "categoria": "Acceso a sistemas",
        "problema": "El sistema muestra error",
        "solucion": "Actualice la pagina, pruebe en otro navegador y tome una captura del mensaje de error si el problema continua.",
        "prioridad_sugerida": "Media",
    },
]


# ==============================
# Entorno Linux/VM y logs
# ==============================
def crear_carpetas_necesarias():
    """Crea las carpetas data/ y logs/ si no existen."""
    os.makedirs(CARPETA_DATA, exist_ok=True)
    os.makedirs(CARPETA_LOGS, exist_ok=True)


def configurar_logs():
    """Configura el archivo de logs del sistema."""
    logging.basicConfig(
        filename=RUTA_LOG,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
    )


def copiar_archivo_raiz_si_existe(nombre_archivo, ruta_destino):
    """Copia un CSV viejo desde la raiz hacia data/ sin borrar el original."""
    ruta_origen = os.path.join(CARPETA_PROYECTO, nombre_archivo)

    if os.path.exists(ruta_destino):
        return

    if os.path.exists(ruta_origen):
        shutil.copy2(ruta_origen, ruta_destino)
        logging.info("Archivo migrado a data/: %s", ruta_destino)


def crear_soluciones_si_no_existen():
    """Crea data/soluciones.csv si no existe, sin sobrescribir datos existentes."""
    if os.path.exists(RUTA_SOLUCIONES):
        return

    with open(RUTA_SOLUCIONES, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPO_SOLUCIONES, delimiter=SEPARADOR_CSV)
        escritor.writeheader()
        escritor.writerows(SOLUCIONES_INICIALES)

    logging.info("Archivo de soluciones creado: %s", RUTA_SOLUCIONES)


def crear_tickets_si_no_existen():
    """Crea data/tickets.csv si no existe, sin borrar registros anteriores."""
    if os.path.exists(RUTA_TICKETS):
        return

    with open(RUTA_TICKETS, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPO_TICKETS, delimiter=SEPARADOR_CSV)
        escritor.writeheader()

    logging.info("Archivo de tickets creado: %s", RUTA_TICKETS)


def inicializar_entorno():
    """Prepara carpetas, logs y CSVs necesarios para ejecutar el programa."""
    crear_carpetas_necesarias()
    configurar_logs()
    copiar_archivo_raiz_si_existe(ARCHIVO_SOLUCIONES, RUTA_SOLUCIONES)
    copiar_archivo_raiz_si_existe(ARCHIVO_TICKETS, RUTA_TICKETS)
    crear_soluciones_si_no_existen()
    crear_tickets_si_no_existen()


# ==============================
# Manejo de archivos CSV
# ==============================
def leer_csv(ruta_archivo):
    """Lee un archivo CSV y devuelve una lista de diccionarios."""
    try:
        with open(ruta_archivo, "r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo, delimiter=SEPARADOR_CSV)
            filas = list(lector)
            logging.info("Archivo CSV cargado: %s (%s registros)", ruta_archivo, len(filas))
            return filas
    except FileNotFoundError:
        logging.error("No se encontro el archivo CSV: %s", ruta_archivo)
        return []
    except csv.Error as error:
        logging.error("Error controlado al leer CSV %s: %s", ruta_archivo, error)
        return []


def leer_soluciones():
    """Lee la base de conocimientos desde data/soluciones.csv."""
    return leer_csv(RUTA_SOLUCIONES)


def leer_tickets():
    """Lee los tickets registrados desde data/tickets.csv."""
    return leer_csv(RUTA_TICKETS)


# ==============================
# Funciones de interaccion
# ==============================
def mostrar_opciones(titulo, opciones):
    """Muestra una lista numerada de opciones."""
    print(f"\n{titulo}")
    for indice, opcion in enumerate(opciones, start=1):
        print(f"{indice}. {opcion}")


def pedir_opcion(mensaje, cantidad_opciones):
    """Solicita una opcion numerica y valida que este dentro del rango."""
    while True:
        opcion = input(mensaje).strip()

        if not opcion.isdigit():
            print("Error: ingrese una opcion numerica.")
            logging.warning("Entrada invalida: opcion no numerica")
            continue

        numero_opcion = int(opcion)

        if numero_opcion < 1 or numero_opcion > cantidad_opciones:
            print("Error: la opcion ingresada no es valida.")
            logging.warning("Entrada invalida: opcion fuera de rango")
            continue

        return numero_opcion


def pedir_nombre_empleado():
    """Pide el nombre del empleado que inicia el proceso de soporte."""
    while True:
        nombre = input("\nIngrese su nombre y apellido: ").strip()

        if nombre:
            return nombre

        print("Error: el nombre del empleado no puede estar vacio.")
        logging.warning("Entrada invalida: nombre vacio")


def pedir_respuesta_si_no(mensaje):
    """Valida una respuesta afirmativa o negativa."""
    while True:
        respuesta = input(mensaje).strip().lower()

        if respuesta in ("si", "s", "sí"):
            return True

        if respuesta == "no":
            return False

        print("Error: responda si o no.")
        logging.warning("Entrada invalida: respuesta si/no")


def pedir_descripcion():
    """Solicita una descripcion del problema para poder generar el ticket."""
    while True:
        descripcion = input("Describa brevemente que ocurre para registrar el ticket: ").strip()

        if descripcion:
            return descripcion

        print("Error: la descripcion no puede estar vacia.")
        logging.warning("Entrada invalida: descripcion vacia")


# ==============================
# Logica del chatbot
# ==============================
def obtener_problemas_por_categoria(soluciones, categoria):
    """Filtra los problemas frecuentes segun la categoria seleccionada."""
    problemas = []

    for solucion in soluciones:
        if solucion.get("categoria") == categoria:
            problemas.append(solucion.get("problema", ""))

    return problemas


def obtener_categorias_desde_soluciones(soluciones):
    """Obtiene las categorias disponibles desde el archivo de soluciones."""
    categorias = []

    for solucion in soluciones:
        categoria = solucion.get("categoria", "").strip()
        if categoria and categoria not in categorias:
            categorias.append(categoria)

    if categorias:
        return categorias

    return CATEGORIAS


def buscar_solucion(soluciones, categoria, problema):
    """Busca la solucion asociada a una categoria y problema."""
    for solucion in soluciones:
        if solucion.get("categoria") == categoria and solucion.get("problema") == problema:
            return solucion

    return None


def obtener_siguiente_id_ticket():
    """Calcula el siguiente identificador de ticket de manera incremental."""
    ultimo_id = 0

    for ticket in leer_tickets():
        id_ticket = ticket.get("id_ticket", "")

        if id_ticket.isdigit():
            ultimo_id = max(ultimo_id, int(id_ticket))

    return ultimo_id + 1


def generar_ticket(empleado, categoria, problema, descripcion, prioridad):
    """Agrega un nuevo ticket al archivo data/tickets.csv sin borrar los anteriores."""
    id_ticket = obtener_siguiente_id_ticket()
    fecha_creacion = datetime.now().strftime("%Y-%m-%d")

    nuevo_ticket = {
        "id_ticket": str(id_ticket),
        "fecha_creacion": fecha_creacion,
        "empleado": empleado,
        "categoria": categoria,
        "problema": problema,
        "descripcion": descripcion,
        "prioridad": prioridad,
        "estado": "Abierto",
    }

    with open(RUTA_TICKETS, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPO_TICKETS, delimiter=SEPARADOR_CSV)
        escritor.writerow(nuevo_ticket)

    logging.info("Ticket generado: %s", nuevo_ticket)
    return nuevo_ticket


def imprimir_encabezado():
    """Muestra el encabezado del programa por consola."""
    print("==============================================")
    print("Mesa de Ayuda Interna - Empresa Demo")
    print("Soporte Tecnico Nivel 1")
    print("Ejecucion local por consola")
    print("==============================================")


def ejecutar_flujo(empleado, categoria, problema, caso_resuelto, descripcion=""):
    """Ejecuta la parte central del chatbot con datos ya seleccionados."""
    estado_usuario = ESTADO_SELECCIONAR_PROBLEMA
    soluciones = leer_soluciones()
    solucion = buscar_solucion(soluciones, categoria, problema)

    logging.info("Categoria seleccionada: %s", categoria)
    logging.info("Problema seleccionado: %s", problema)

    if solucion is None:
        print("No se encontro una solucion automatica para el problema seleccionado.")
        logging.warning("No se encontro solucion para categoria=%s problema=%s", categoria, problema)
        prioridad = "Media"
    else:
        estado_usuario = ESTADO_MOSTRAR_SOLUCION
        prioridad = solucion.get("prioridad_sugerida", "Media")
        print("\nSolucion sugerida:")
        print(solucion.get("solucion", "No hay detalle de solucion cargado."))
        print(f"Prioridad si se genera ticket: {prioridad}")
        logging.info("Solucion mostrada para problema: %s", problema)

    estado_usuario = ESTADO_CONFIRMAR_RESOLUCION

    if caso_resuelto:
        estado_usuario = ESTADO_FIN
        print("\nCaso cerrado automaticamente. No se genero ticket.")
        print("Gracias por usar la mesa de ayuda interna.")
        logging.info("Caso cerrado sin ticket. Estado=%s", estado_usuario)
        return None

    estado_usuario = ESTADO_CREAR_TICKET
    ticket = generar_ticket(empleado, categoria, problema, descripcion, prioridad)

    estado_usuario = ESTADO_FIN
    print("\nTicket generado correctamente.")
    print(f"Numero de ticket: {ticket['id_ticket']}")
    print(f"Prioridad: {ticket['prioridad']}")
    print(f"Fecha: {ticket['fecha_creacion']}")
    print("Estado: Abierto")
    logging.info("Flujo finalizado. Estado=%s", estado_usuario)
    return ticket


def ejecutar_chatbot():
    """Ejecuta el simulador local del chatbot de Soporte Tecnico Nivel 1."""
    logging.info("Inicio del programa en modo interactivo")
    soluciones = leer_soluciones()
    estado_usuario = ESTADO_INICIO

    imprimir_encabezado()

    empleado = pedir_nombre_empleado()

    estado_usuario = ESTADO_SELECCIONAR_CATEGORIA
    categorias = obtener_categorias_desde_soluciones(soluciones)
    mostrar_opciones("Categorias disponibles:", categorias)
    numero_categoria = pedir_opcion("Seleccione una categoria: ", len(categorias))
    categoria = categorias[numero_categoria - 1]

    problemas = obtener_problemas_por_categoria(soluciones, categoria)

    if not problemas:
        print("No hay problemas frecuentes cargados para la categoria seleccionada.")
        logging.error("Error controlado: categoria sin problemas cargados: %s", categoria)
        logging.info("Cierre del programa. Estado=%s", ESTADO_FIN)
        return

    mostrar_opciones(f"Problemas frecuentes de {categoria}:", problemas)
    numero_problema = pedir_opcion("Seleccione un problema: ", len(problemas))
    problema = problemas[numero_problema - 1]

    solucion = buscar_solucion(soluciones, categoria, problema)
    if solucion is None:
        prioridad = "Media"
        print("No se encontro una solucion automatica para el problema seleccionado.")
        logging.warning("No se encontro solucion para problema seleccionado")
    else:
        prioridad = solucion.get("prioridad_sugerida", "Media")
        print("\nSolucion sugerida:")
        print(solucion.get("solucion", "No hay detalle de solucion cargado."))
        print(f"Prioridad si se genera ticket: {prioridad}")

    logging.info("Categoria seleccionada: %s", categoria)
    logging.info("Problema seleccionado: %s", problema)
    logging.info("Solucion mostrada para problema: %s", problema)

    estado_usuario = ESTADO_CONFIRMAR_RESOLUCION
    caso_resuelto = pedir_respuesta_si_no("\nLa solucion resolvio el problema? (si/no): ")

    if caso_resuelto:
        estado_usuario = ESTADO_FIN
        print("\nCaso cerrado automaticamente. No se genero ticket.")
        print("Gracias por usar la mesa de ayuda interna.")
        logging.info("Cierre del programa. Estado=%s", estado_usuario)
        return

    estado_usuario = ESTADO_SOLICITAR_DESCRIPCION
    print("\nSe generara un ticket para que Soporte Tecnico Nivel 1 revise el caso.")
    descripcion = pedir_descripcion()

    estado_usuario = ESTADO_CREAR_TICKET
    ticket = generar_ticket(empleado, categoria, problema, descripcion, prioridad)

    estado_usuario = ESTADO_FIN
    print("\nTicket generado correctamente.")
    print(f"Numero de ticket: {ticket['id_ticket']}")
    print(f"Prioridad: {ticket['prioridad']}")
    print(f"Fecha: {ticket['fecha_creacion']}")
    print("Estado: Abierto")
    logging.info("Cierre del programa. Estado=%s", estado_usuario)


# ==============================
# Modos de ejecucion
# ==============================
def ejecutar_demo():
    """Ejecuta una demostracion automatica sin pedir datos por consola."""
    logging.info("Inicio del programa en modo demo")
    imprimir_encabezado()
    print("\nModo demo automatico")

    soluciones = leer_soluciones()
    solucion_demo = soluciones[0] if soluciones else {}
    empleado = "Usuario Demo"
    categoria = solucion_demo.get("categoria", "Internet")
    problema = solucion_demo.get("problema", "Sin conexion a internet")
    caso_resuelto = False
    descripcion = "Demo: el equipo sigue sin conexion despues de reiniciar."

    print(f"Empleado: {empleado}")
    print(f"Categoria seleccionada: {categoria}")
    print(f"Problema seleccionado: {problema}")

    ejecutar_flujo(empleado, categoria, problema, caso_resuelto, descripcion)
    logging.info("Cierre del programa en modo demo")


def mostrar_estado():
    """Muestra un resumen del sistema y las ubicaciones absolutas."""
    logging.info("Inicio del programa en modo estado")
    soluciones = leer_soluciones()
    tickets = leer_tickets()

    print(f"{NOMBRE_SISTEMA} - estado")
    print(f"Soluciones cargadas: {len(soluciones)}")
    print(f"Tickets registrados: {len(tickets)}")
    print(f"Archivo de soluciones: {RUTA_SOLUCIONES}")
    print(f"Archivo de tickets: {RUTA_TICKETS}")
    print(f"Archivo de log: {RUTA_LOG}")
    logging.info("Cierre del programa en modo estado")


def ejecutar_servicio():
    """Ejecuta un modo simple preparado para systemd."""
    servicio_activo = True

    def finalizar_servicio(signum, frame):
        nonlocal servicio_activo
        servicio_activo = False
        logging.info("Senal de finalizacion recibida: %s", signum)

    signal.signal(signal.SIGTERM, finalizar_servicio)
    signal.signal(signal.SIGINT, finalizar_servicio)

    logging.info("Servicio activo")
    print("Servicio activo. Presione Ctrl+C para finalizar.")

    try:
        while servicio_activo:
            logging.info("Servicio en ejecucion")
            time.sleep(60)
    except KeyboardInterrupt:
        logging.info("Servicio interrumpido por teclado")
    finally:
        logging.info("Cierre del servicio")
        print("Servicio finalizado correctamente.")


def crear_parser():
    """Define los argumentos disponibles para ejecutar el programa."""
    parser = argparse.ArgumentParser(description=NOMBRE_SISTEMA)
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--demo", action="store_true", help="ejecuta una demostracion automatica")
    grupo.add_argument("--estado", action="store_true", help="muestra el estado de archivos y registros")
    grupo.add_argument("--servicio", action="store_true", help="ejecuta el modo preparado para systemd")
    grupo.add_argument(
        "--version",
        action="store_true",
        help="muestra la version del sistema",
    )
    return parser


def main():
    """Punto de entrada principal."""
    inicializar_entorno()
    parser = crear_parser()
    argumentos = parser.parse_args()

    if argumentos.version:
        print(f"{NOMBRE_SISTEMA} - version {VERSION}")
        logging.info("Version consultada: %s", VERSION)
    elif argumentos.estado:
        mostrar_estado()
    elif argumentos.demo:
        ejecutar_demo()
    elif argumentos.servicio:
        ejecutar_servicio()
    else:
        ejecutar_chatbot()


if __name__ == "__main__":
    main()
