import unittest
from unittest.mock import Mock
from Negocio.cliente_api import ClienteAPI, ErrorAPI

class ClienteAPITests(unittest.TestCase):
    def setUp(self):
        self.session = Mock()
        self.cliente = ClienteAPI(session=self.session)

    def respuesta(self, status, payload=None, content=b"json"):
        r = Mock()
        r.status_code = status
        r.content = content
        r.text = "respuesta"
        r.json.return_value = payload
        return r

    def test_get_todos(self):
        self.session.request.return_value = self.respuesta(200, [{"id": 1}])
        self.assertEqual(self.cliente.obtener_todos("comments"), [{"id": 1}])

    def test_post_acepta_201(self):
        self.session.request.return_value = self.respuesta(201, {"id": 101})
        self.assertEqual(self.cliente.crear("albums", {"title": "A"}), {"id": 101})

    def test_put_acepta_200(self):
        self.session.request.return_value = self.respuesta(200, {"id": 2})
        self.assertEqual(self.cliente.actualizar("todos", 2, {"completed": True}), {"id": 2})

    def test_delete_acepta_204(self):
        self.session.request.return_value = self.respuesta(204, None, b"")
        self.assertIsNone(self.cliente.eliminar("photos", 3))

    def test_rechaza_http_no_2xx(self):
        self.session.request.return_value = self.respuesta(404)
        with self.assertRaises(ErrorAPI):
            self.cliente.obtener_por_id("users", 999)

    def test_rechaza_recurso_desconocido(self):
        with self.assertRaises(ValueError):
            self.cliente.obtener_todos("unknown")

    def test_rechaza_id_invalido(self):
        with self.assertRaises(ValueError):
            self.cliente.obtener_por_id("posts", 0)

if __name__ == "__main__":
    unittest.main()
