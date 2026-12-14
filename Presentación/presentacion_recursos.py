"""Flujo CRUD de presentación reutilizable para cada recurso."""
from Negocio.negocio_recursos import obtener_todos, obtener_por_id, crear, actualizar, eliminar
from .validaciones import leer_id, solicitar_datos
from .formato import mostrar_resultado

def ejecutar_operacion(recurso, opcion):
    if opcion == "1":
        mostrar_resultado(obtener_todos(recurso))
    elif opcion == "2":
        mostrar_resultado(obtener_por_id(recurso, leer_id()))
    elif opcion == "3":
        mostrar_resultado(crear(recurso, solicitar_datos(recurso)))
    elif opcion == "4":
        identificador = leer_id("ID del elemento que desea actualizar: ")
        mostrar_resultado(actualizar(recurso, identificador, solicitar_datos(recurso)))
    elif opcion == "5":
        identificador = leer_id("ID del elemento que desea eliminar: ")
        mostrar_resultado(eliminar(recurso, identificador))
        print("Solicitud DELETE completada. JSONPlaceholder no persiste cambios.")
    elif opcion == "6":
        return False
    else:
        print("Opción inválida.")
    return True

def menu_recurso(recurso):
    while True:
        print(f"\n--- CRUD {recurso.upper()} ---")
        print("1. GET - Consultar todos")
        print("2. GET - Consultar por ID")
        print("3. POST - Crear")
        print("4. PUT - Actualizar")
        print("5. DELETE - Eliminar")
        print("6. Volver")
        opcion = input("Seleccione una opción: ").strip()
        try:
            if not ejecutar_operacion(recurso, opcion):
                break
        except (ValueError, RuntimeError) as exc:
            print(f"Operación no completada: {exc}")
        except KeyboardInterrupt:
            print("\nOperación cancelada.")
