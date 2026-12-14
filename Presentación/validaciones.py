"""Validación y conversión de datos ingresados por consola."""
import json
from Auxiliares.urls import RECURSOS

def leer_id(mensaje="Ingrese el ID: "):
    while True:
        valor = input(mensaje).strip()
        try:
            identificador = int(valor)
            if identificador > 0:
                return identificador
        except ValueError:
            pass
        print("Error: ingrese un ID entero positivo.")

def _leer_json(mensaje, campo):
    while True:
        valor = input(mensaje).strip()
        try:
            return json.loads(valor)
        except json.JSONDecodeError:
            print(f"Formato inválido para {campo}. Ingrese un JSON válido.")

def solicitar_datos(recurso):
    if recurso not in RECURSOS:
        raise ValueError("Recurso no permitido.")
    datos = {}
    for campo in RECURSOS[recurso]["campos"]:
        if recurso == "todos" and campo == "completed":
            while True:
                valor = input("completed (true/false): ").strip().lower()
                if valor in ("true", "false"):
                    datos[campo] = valor == "true"
                    break
                print("Ingrese true o false.")
        elif recurso == "users" and campo in ("address", "company"):
            datos[campo] = _leer_json(f"{campo} (JSON): ", campo)
            if not isinstance(datos[campo], dict):
                print(f"{campo} debe ser un objeto JSON.")
                datos[campo] = _leer_json(f"{campo} (JSON): ", campo)
        else:
            datos[campo] = input(f"{campo}: ").strip()
    return datos
