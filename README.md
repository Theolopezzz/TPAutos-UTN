# API CRUD de Ventas de Autos

## Descripción

API REST desarrollada con **FastAPI**, **SQLModel** y **PostgreSQL** para gestionar autos y sus ventas. Implementa operaciones CRUD (Crear, Leer, Actualizar, Eliminar), validaciones, relaciones entre entidades y documentación automática mediante Swagger UI.

---

## Tecnologías

- Python 3.10+
- FastAPI 0.115.0
- SQLModel 0.0.22
- PostgreSQL 15+
- Uvicorn (ASGI server)

---

## Contenido del repositorio

- `main.py` – punto de entrada con las rutas y configuración de FastAPI.
- `models.py` – modelos SQLModel (Auto, Venta).
- `crud.py` – funciones de acceso a datos.
- `schemas.py` – (opcional) esquemas/DTO si los separás del modelo.
- `requirements.txt` – dependencias.
- `.env` – variables de entorno (no subir al repo con credenciales reales).

---

## Instalación y ejecución (rápido)

> Las instrucciones siguientes funcionan en Windows/macOS/Linux. Donde corresponda, verás alternativas.

1. **Clonar el repositorio**

```bash
git clone https://github.com/tu-usuario/proyecto-autos.git
cd proyecto-autos
```

2. **Crear y activar entorno virtual**

- Windows (PowerShell / CMD):

```bash
python -m venv venv
venv\Scripts\activate
```

- macOS / Linux:

```bash
python -m venv venv
source venv/bin/activate
```

3. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

4. **Configurar PostgreSQL**

- Crear la base de datos (por ejemplo `autos_db`) y un usuario con contraseña.
- Ejemplo con psql (ajustá usuario/contraseña según tu sistema):

```sql
CREATE DATABASE autos_db;
-- Si necesitás crear usuario
-- CREATE USER postgres WITH PASSWORD '123456';
-- GRANT ALL PRIVILEGES ON DATABASE autos_db TO postgres;
```

5. **Crear el archivo `.env` en la raíz del proyecto**

```bash
# .env
DATABASE_URL=postgresql://postgres:123456@localhost:5432/autos_db
```

6. **Iniciar la API (modo desarrollo)**

```bash
uvicorn main:app --reload
```

7. **Abrir la documentación interactiva (Swagger UI)**

Visitar:

```
http://localhost:8000/docs
```

---

## Archivo `requirements.txt` sugerido

```
fastapi==0.115.0
uvicorn[standard]
sqlmodel==0.0.22
psycopg2-binary
python-dotenv
```

---

## Funcionalidades principales

- ✅ CRUD de **Autos** (crear, listar, obtener, actualizar, eliminar)
- ✅ CRUD de **Ventas** (crear, listar, obtener, actualizar, eliminar)
- ✅ Relación **1 (Auto) : N (Ventas)**
- ✅ Validaciones: año (1900–año actual), chasis único y alfanumérico, precio > 0
- ✅ Búsqueda por número de chasis, por comprador y por `auto_id`
- ✅ Documentación automática con Swagger UI
- ✅ Paginación para listados

---

## Endpoints clave

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/autos` | Crear un auto |
| GET | `/autos/{id}/with-ventas` | Obtener un auto con sus ventas |
| GET | `/autos` | Listar autos (con paginación) |
| POST | `/ventas` | Crear una venta (requiere `auto_id` válido) |
| GET | `/ventas/{id}/with-auto` | Obtener una venta con información del auto |
| GET | `/ventas/comprador/{nombre}` | Buscar ventas por comprador |

---

## Ejemplo rápido: crear y vender

### 1) Crear un auto (payload JSON)

```json
{
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2023,
  "numero_chasis": "TOY2023COR123456"
}
```

### 2) Crear una venta para ese auto (payload JSON)

```json
{
  "nombre_comprador": "Juan Pérez",
  "precio": 25000.00,
  "auto_id": 1,
  "fecha_venta": "2024-03-15T10:30:00"
}
```

> Probá ambos desde Swagger UI (`/docs`) para ver validaciones y respuestas.

---

## Notas de validación y reglas de negocio

- `numero_chasis` debe ser único y alfanumérico.
- `año` válido entre 1900 y el año actual.
- `precio` de la venta debe ser mayor que 0.
- Al eliminar un auto, se puede optar entre **borrar en cascada** sus ventas o **prohibir** la eliminación si tiene ventas asociadas (decidí la política en `crud.py`).

---

## Testing rápido

- Usá herramientas como **HTTPie**, **curl**, **Postman** o **Swagger UI** para probar los endpoints.

Ejemplo con `curl`:

```bash
curl -X POST "http://localhost:8000/autos" -H "Content-Type: application/json" -d '{"marca":"Toyota","modelo":"Corolla","año":2023,"numero_chasis":"TOY2023COR123456"}'
```

---

## Autor

**Theo Lopez Lovatto**  
📧 lopeztheo565@gmail.com

🎓 Trabajo Práctico – Programación IV
Universidad Tecnológica Nacional
Noviembre 2025

---

## Licencia

MIT License — podés cambiarla si lo deseás.