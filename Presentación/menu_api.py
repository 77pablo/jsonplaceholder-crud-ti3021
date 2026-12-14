"""Menú principal y submenús de recursos."""
from Auxiliares.urls import RECURSOS
from .presentacion_recursos import menu_recurso

def menu_principal():
    while True:
        print("\n=== CLIENTE CRUD JSONPLACEHOLDER ===")
        for numero, recurso in enumerate(RECURSOS, start=1):
            print(f"{numero}. {recurso}")
        print("0. Salir")
        opcion = input("Seleccione un recurso: ").strip()
        if opcion == "0":
            print("Hasta pronto.")
            return
        if opcion.isdigit() and 1 <= int(opcion) <= len(RECURSOS):
            recurso = list(RECURSOS)[int(opcion) - 1]
            menu_recurso(recurso)
        else:
            print("Opción inválida.")
