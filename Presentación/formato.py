"""Presentación consistente de respuestas JSON."""
import json
from prettytable import PrettyTable

def mostrar_resultado(resultado):
    if isinstance(resultado, list):
        if not resultado:
            print("La consulta no devolvió registros.")
            return
        tabla = PrettyTable()
        claves = list(resultado[0].keys())
        tabla.field_names = claves
        for elemento in resultado:
            tabla.add_row([json.dumps(elemento.get(k), ensure_ascii=False) if isinstance(elemento.get(k), (dict, list)) else elemento.get(k) for k in claves])
        print(tabla)
    else:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
