"""Funciones de negocio por recurso."""
from .cliente_api import ClienteAPI

_cliente = ClienteAPI()

def obtener_todos(recurso):
    return _cliente.obtener_todos(recurso)

def obtener_por_id(recurso, identificador):
    return _cliente.obtener_por_id(recurso, identificador)

def crear(recurso, datos):
    return _cliente.crear(recurso, datos)

def actualizar(recurso, identificador, datos):
    return _cliente.actualizar(recurso, identificador, datos)

def eliminar(recurso, identificador):
    return _cliente.eliminar(recurso, identificador)
