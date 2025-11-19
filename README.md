# API CRUD de Ventas de Autos

## Descripción

API REST desarrollada con **FastAPI**, **SQLModel** y **PostgreSQL** para gestionar autos y sus ventas. Implementa todas las operaciones CRUD (Crear, Leer, Actualizar, Eliminar) con validaciones, relaciones entre entidades y documentación automática.

## Tecnologías

- FastAPI 0.115.0  
- SQLModel 0.0.22  
- PostgreSQL 15+  
- Python 3.10+  
- Uvicorn  

## Instalación

1. **Clona el repositorio** (o copia los archivos):
   ```bash
   git clone https://github.com/tu-usuario/proyecto-autos.git
   cd proyecto-autos

2. **Crea y activa el entorno virtual**
    ```bash
    python -m venv venv
    venv\Scripts\activate  # Windows
    # source venv/bin/activate  # macOS/Linux

3. **Instala dependencias**
    ```bash
    pip install -r requirements.txt

4. **Configura PostgreSQL**
    Crea la base de datos: autos_db
    Asegúrate de que el usuario sea postgres y la contraseña sea 123456 (o cámbiala en .env)

5. **Crea el archivo .env en la raíz**
    ```bash
    DATABASE_URL=postgresql://postgres:123456@localhost:5432/autos_db

6. **Inicia la API**
    ```bash
    uvicorn main:app --reload

7. **Abre la documentación**
    ```bash
    http://localhost:8000/docs


Funcionalidades
✅ Crear, leer, actualizar y eliminar autos
✅ Crear, leer, actualizar y eliminar ventas
✅ Vincular ventas con autos (relación 1:N)
✅ Validaciones: año (1900–actual), chasis único y alfanumérico, precio > 0
✅ Búsqueda por chasis, comprador y auto_id
✅ Documentación interactiva (Swagger UI)
✅ Paginación en listados

Endpoints Clave
Método,Ruta,Descripción
POST,/autos,Crear un auto
GET,/autos/{id}/with-ventas,Auto con sus ventas
POST,/ventas,Crear una venta (requiere auto_id válido)
GET,/ventas/{id}/with-auto,Venta con información del auto
GET,/ventas/comprador/{nombre},Buscar ventas por comprador

Prueba rápida

1. Crea un auto:
    ```bash
    {
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2023,
  "numero_chasis": "TOY2023COR123456"
    }

2. Crea una venta para ese auto:
    ```bash
    {
  "nombre_comprador": "Juan Pérez",
  "precio": 25000.00,
  "auto_id": 1,
  "fecha_venta": "2024-03-15T10:30:00"
    }

3. Ve a http://localhost:8000/docs para probar todos los endpoints.

Autor
Theo Lopez Lovatto
📧 lopeztheo565@gmail.com

🎓 Trabajo Práctico – Programación IV
Universidad Tecnológica Nacional
Noviembre 2025 