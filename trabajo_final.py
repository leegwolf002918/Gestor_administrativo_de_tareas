#-----------------------
#IMPORTS
#-----------------------
import os
import json
from datetime import datetime


#-----------------------
#CONSTANTES
#-----------------------
ARCHIVO = "Optimización_empresa_software.json"
SEPARADOR = "-" * 10


#-----------------------
#FUNCIONES DE ARCHIVO
#-----------------------
def cargar_proyecto():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    return[]


def guardar_proyecto(proyectos):
    crear_backup()
    limpiar_backups()
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(proyectos, archivo, indent=4, ensure_ascii=False)


#-----------------------
#VALIDACIONES
#-----------------------
def validar_prioridad(prioridad):
    prioridades_validas = ["Alta", "Media", "Baja"]
    if prioridad.capitalize() in prioridades_validas:
        return prioridad.capitalize()
    else:
        print(SEPARADOR)
        print("Error: Selecciona una prioridad valida")
        print(SEPARADOR)
        return None


def validar_fecha(fecha):
    try:
        fecha_agregada = datetime.strptime(fecha, "%Y-%m-%d").date()
        if fecha_agregada < datetime.now().date():
            print(SEPARADOR)
            print("Error")
            print("Indica una fecha posterior")
            print(SEPARADOR)
            return None
        return fecha_agregada.strftime("%Y-%m-%d")
    except ValueError:
        print(SEPARADOR)
        print("Error")
        print("Ingresa YYYY-MM-DD")
        print(SEPARADOR)
        return None


def generar_id(proyectos):
    if not proyectos:
        return 1
    return max(t["id"] for t in proyectos) + 1


#-----------------------
#OPERACIONES CRUD
#-----------------------
def crear_proyecto(proyectos):
    print(SEPARADOR)
    titulo_proyecto = input("Cual es el nombre del proyecto: ")
    descripcion = input("Descripción del proyecto: ")
    responsable = input("Persona(s) encargadas del proyecto: ")
    print(SEPARADOR)
    while True:
        fecha = input("fecha limite para este proyecto[YYYY-MM-DD]: ")
        fecha_validada = validar_fecha(fecha)
        if fecha_validada:
            break
    while True:
        prioridad = input("Prioridad del proyecto [Alta - Media - Baja]: ")
        prioridad_validada = validar_prioridad(prioridad)
        if prioridad_validada:
            break
    nuevo_proyecto = {
        "id": generar_id(proyectos),
        "titulo_proyecto": titulo_proyecto,
        "descripcion": descripcion,
        "responsable": responsable,
        "fecha_limite": fecha_validada,
        "prioridad": prioridad_validada,
        "estado": "pendiente"
    }
    proyectos.append(nuevo_proyecto)
    guardar_proyecto(proyectos)
    print(SEPARADOR)
    print("El proyecto se ha guardado de manera exitosa")
    print(SEPARADOR)


def visualizar_proyecto(proyectos):
    if not proyectos:
        print("No hay proyectos registrados")
        return
    fecha_actual = datetime.now().date()
    proyectos.sort(key=lambda x: datetime.strptime(x["fecha_limite"], "%Y-%m-%d"))#AQUIIIIIIIIII
    for p in proyectos:
        fecha_proyecto = datetime.strptime(p["fecha_limite"], "%Y-%m-%d").date()
        dias_restantes = (fecha_proyecto - fecha_actual).days
        estado_auto = ""
        if dias_restantes < 0:
            estado_auto = "Tarea vencida"
        elif dias_restantes < 3:
            estado_auto = "Tarea proxima a vencer"
        print(SEPARADOR)
        print(f"ID: {p['id']}")
        print(f"titulo del proyecto: {p['titulo_proyecto']}")
        print(f"descripción: {p['descripcion']}")
        print(f"Fecha Limite: {p['fecha_limite']}({dias_restantes} dias) {estado_auto}")
        print(f"responsable: {p['responsable']}")
        print(f"prioridad: {p['prioridad']}")
        print(f"estado: {p['estado']}")
        print(SEPARADOR)


def actualizar_proyecto(proyectos):
    try:
        id_proyecto = int(input("Ingresa el ID del proyecto: "))
    except ValueError:
        print(SEPARADOR)
        print("El ID brindado es incorrecto")
        print(SEPARADOR)
        return
    for p in proyectos:
        if p["id"] == id_proyecto:
            p["titulo_proyecto"] = input("Nuevo titulo: ")
            p["descripcion"] = input("Nueva descripción: ")
            p["responsable"] = input("Nuevo(s) Responsable(s): ")
            while True:
                nueva_fecha = input("Nueva fecha limite[YYYY-MM-DD]: ")
                fecha_validada = validar_fecha(nueva_fecha)
                if fecha_validada:
                    p["fecha_limite"] = fecha_validada
                    break
            while True:
                nueva_prioridad = input("Nueva prioridad[Alta/Media/Baja]: ")
                prioridad_validada = validar_prioridad(nueva_prioridad)
                if prioridad_validada:
                    p["prioridad"] = prioridad_validada
                    break
            while True:
                estado = input("Estado [Pendiente/Completo]: ").capitalize()
                if estado in ["Pendiente", "Completo"]:
                    p["estado"] = estado
                    break
                else:
                    print("Estado inválido")
            guardar_proyecto(proyectos)
            print(SEPARADOR)
            print("Proyecto actualizado correctamente")
            print(SEPARADOR)
            return
    print(SEPARADOR)
    print("Proyecto no encontrado")
    print(SEPARADOR)


def eliminar_proyecto(proyectos):
    try:
        id_proyecto=int(input("Ingresa el ID del proyecto a eliminar: "))
    except ValueError:
        print("ID invalido")
        return
    for p in proyectos:
        if p["id"] == id_proyecto:
            proyectos.remove(p)
            guardar_proyecto(proyectos)
            print(SEPARADOR)
            print("proyecto Eliminado correctamente")
            print(SEPARADOR)
            return
    print("Tarea no encontrada")


#-----------------------
#BACKUPS
#-----------------------
def crear_backup():
    if not os.path.exists(ARCHIVO):
        return
    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nombre_backup = f"backup_{fecha}.json"
    with open(ARCHIVO, "r", encoding="utf-8") as original:
        datos = json.load(original)
    with open(nombre_backup, "w", encoding="utf-8") as copia:
        json.dump(datos, copia, indent=4, ensure_ascii=False)
    print(f"Backup creado: {nombre_backup}")


def limpiar_backups():
    backups = [f for f in os.listdir() if f.startswith("backup_")]
    backups.sort(key=os.path.getmtime)
    while len(backups) > 5:
        os.remove(backups[0])
        backups.pop(0)


#-----------------------
#EXPORTACIONES
#-----------------------
def exportar_proyecto_json(proyectos):
    if not proyectos:
        print(SEPARADOR)
        print("No hay proyectos registrados")
        print(SEPARADOR)
        return
    nombre_archivo = input("Ingresa el nombre del archivo: ").strip()
    if not nombre_archivo:
        print("Nombre de archivo inválido")
        return
    if not nombre_archivo.endswith(".json"):
        nombre_archivo += ".json"
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(proyectos, archivo, indent=4, ensure_ascii=False)
    print(SEPARADOR)
    print(f"Los proyectos fueron exportados correctamente como {nombre_archivo}")
    print(SEPARADOR)


#-----------------------
#MENÚ
#-----------------------
def menu():
    proyectos = cargar_proyecto()
    while True:
        print("\n" + SEPARADOR)
        print("   GESTOR DE PRODUCTIVIDAD")
        print(SEPARADOR)
        print("1) Crear proyecto")
        print("2) Actualizar proyecto")
        print("3) Mostrar proyectos")
        print("4) Eliminar proyecto")
        print("5) Exportar a JSON")
        print("6) Crear backup")
        print("7) Limpiar backups")
        print("8) Salir")


        opcion = input("Selecciona una opción: ")
        if opcion == "1":
            crear_proyecto(proyectos)
        elif opcion == "2":
            actualizar_proyecto(proyectos)
        elif opcion == "3":
            visualizar_proyecto(proyectos)
        elif opcion == "4":
            eliminar_proyecto(proyectos)
        elif opcion == "5":
            exportar_proyecto_json(proyectos)
        elif opcion == "6":
            crear_backup()
        elif opcion == "7":
            limpiar_backups()
        elif opcion == "8":
            break
        else:
            print("Opción Invalida")


if __name__ == "__main__":
    menu()