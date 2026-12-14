"""URLs y metadatos de los recursos JSONPlaceholder."""
BASE_URL = "https://jsonplaceholder.typicode.com"
RECURSOS = {
    "posts": {"url": "/posts", "campos": ("userId", "title", "body")},
    "comments": {"url": "/comments", "campos": ("postId", "name", "email", "body")},
    "albums": {"url": "/albums", "campos": ("userId", "title")},
    "photos": {"url": "/photos", "campos": ("albumId", "title", "url", "thumbnailUrl")},
    "todos": {"url": "/todos", "campos": ("userId", "title", "completed")},
    "users": {"url": "/users", "campos": ("name", "username", "email", "address", "phone", "website", "company")},
}

def url_recurso(recurso):
    """Devuelve la URL de un recurso permitido."""
    if recurso not in RECURSOS:
        raise ValueError(f"Recurso no permitido: {recurso}")
    return BASE_URL + RECURSOS[recurso]["url"]

def url_por_id(recurso, identificador):
    """Devuelve la URL de un elemento validando el identificador."""
    if not isinstance(identificador, int) or identificador <= 0:
        raise ValueError("El ID debe ser un entero positivo.")
    return f"{url_recurso(recurso)}/{identificador}"
