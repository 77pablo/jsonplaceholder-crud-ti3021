"""Cliente HTTP reutilizable con validación de respuestas 2xx."""
import requests
from Auxiliares.urls import url_recurso, url_por_id

class ErrorAPI(RuntimeError):
    """Error de comunicación o respuesta no exitosa de la API."""

class ClienteAPI:
    def __init__(self, timeout=10, session=None):
        self.timeout = timeout
        self.session = session or requests.Session()

    def _solicitar(self, metodo, url, datos=None):
        try:
            respuesta = self.session.request(
                metodo, url, json=datos, timeout=self.timeout
            )
        except requests.RequestException as exc:
            raise ErrorAPI(f"No fue posible conectar con JSONPlaceholder: {exc}") from exc
        if not 200 <= respuesta.status_code < 300:
            raise ErrorAPI(f"HTTP {respuesta.status_code}: {respuesta.text[:300]}")
        if respuesta.status_code == 204 or not respuesta.content:
            return None
        try:
            return respuesta.json()
        except ValueError as exc:
            raise ErrorAPI("La API devolvió una respuesta que no es JSON válido.") from exc

    def obtener_todos(self, recurso):
        return self._solicitar("GET", url_recurso(recurso))

    def obtener_por_id(self, recurso, identificador):
        return self._solicitar("GET", url_por_id(recurso, identificador))

    def crear(self, recurso, datos):
        return self._solicitar("POST", url_recurso(recurso), datos)

    def actualizar(self, recurso, identificador, datos):
        return self._solicitar("PUT", url_por_id(recurso, identificador), datos)

    def eliminar(self, recurso, identificador):
        return self._solicitar("DELETE", url_por_id(recurso, identificador))
