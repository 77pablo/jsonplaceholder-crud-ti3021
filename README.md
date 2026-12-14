# Cliente CRUD JSONPlaceholder — TI3021

Aplicación de consola en Python para consumir la API pública JSONPlaceholder y practicar operaciones HTTP CRUD.

## Recursos

Se implementarán flujos equivalentes para:

- `posts`
- `comments`
- `albums`
- `photos`
- `todos`
- `users`

Cada recurso tendrá:

- GET para consultar todos los registros.
- GET por ID.
- POST para crear un registro de prueba.
- PUT para actualizar un registro de prueba.
- DELETE por ID.

## Estructura requerida por las indicaciones

- `Auxiliares/`: URLs, menús y funciones genéricas.
- `Negocio/`: solicitudes HTTP y procesamiento de respuestas.
- `Presentación/`: interacción con el usuario.
- `main.py`: punto de entrada en la raíz.

## Reglas técnicas

- Usar `requests` para solicitudes HTTP.
- Considerar exitosa una respuesta cuyo estado cumpla `200 <= status_code < 300`.
- Validar IDs y entradas.
- Manejar campos específicos de cada recurso.
- Tratar correctamente los objetos anidados de `users` y el booleano `completed` de `todos`.
- Probar entradas inválidas y respuestas HTTP exitosas y erróneas.

> JSONPlaceholder es una API de demostración: POST, PUT y DELETE entregan respuestas simuladas y no persisten cambios permanentemente.

## Instalación y ejecución

```bash
python -m pip install -r requirements.txt
python main.py
```

## Estado

En desarrollo. La implementación se ajustará a las indicaciones de Evaluación Sumativa 4 (TI3021).
