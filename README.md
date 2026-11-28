# 📦 Inventarios API

API REST desarrollada con **FastAPI**, **SQLAlchemy** y **PostgreSQL** para la gestión integral de productos e inventarios.

## 🚀 Tecnologías utilizadas

* **Python 3.13+**
* **FastAPI** – Framework web de alto rendimiento para la construcción de APIs.
* **SQLAlchemy** – ORM y ejecución de consultas SQL.
* **Pydantic v2** – Validación de datos y serialización de esquemas.
* **PostgreSQL + Psycopg 3** – Base de datos relacional y driver de conexión.

---

## 📁 Estructura del proyecto

```text
inventarios/
├── connect/
│   ├── __init__.py
│   └── conexion.py          # Configuración de SQLAlchemy, Engine y sesiones
├── models/
│   ├── __init__.py
│   └── productModel.py      # Modelo de la tabla product en PostgreSQL
├── routers/
│   ├── __init__.py
│   └── productRouters.py    # Endpoints de gestión de productos
├── schemas/
│   ├── __init__.py
│   └── productSchema.py     # Esquemas de validación Pydantic
├── main.py                  # Punto de entrada de la aplicación FastAPI
├── requirements.txt         # Dependencias del proyecto
└── README.md
```

---

## ⚙️ Instalación y configuración

### 1. Clonar el repositorio y crear el entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Instalar dependencias
```bash
pip install "fastapi[standard]" sqlalchemy "psycopg[binary]"
```
*(O si utilizas el archivo de requerimientos)*:
```bash
pip install -r requirements.txt
```

### 3. Configurar la base de datos PostgreSQL
Asegúrate de tener creada la base de datos `db_inventario` en tu servidor PostgreSQL y verifica la cadena de conexión en `connect/conexion.py`:

```python
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg://usuario:password@localhost:5432/db_inventario"
```

---

## ▶️ Ejecución del servidor

Inicia el servidor en modo desarrollo desde la carpeta raíz del proyecto:

```bash
fastapi dev main.py
```

* **API Base:** `http://127.0.0.1:8000`
* **Documentación interactiva (Swagger UI):** `http://127.0.0`
* **Documentación alternativa (ReDoc):** `http://127.0.0`

---

## 📌 Endpoints principales

| Método | Ruta | Descripción |
| :--- | :--- | :--- |
| `GET` | `/` | Verifica que la API esté activa. |
| `GET` | `/products/` | Obtiene el listado completo de productos. |
| `GET` | `/products/{product_id}` | Consulta un producto específico por su ID. |
| `POST` | `/products/` | Registra un nuevo producto en el inventario. |
| `PUT` | `/products/{product_id}` | Actualiza los datos de un producto existente. |
| `DELETE` | `/products/{product_id}` | Elimina un producto del inventario. |

---

## 👤 Autor

* **Emilio Gomez** – [https://moleculaxapp.vercel.app/](https://moleculaxapp.vercel.app/)