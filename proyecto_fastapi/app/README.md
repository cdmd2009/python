
# API de Gestión de Facturación

API REST desarrollada con FastAPI para la administración de clientes, facturas y transacciones financieras.

El proyecto utiliza una estructura modular para mejorar la organización del código, facilitar el mantenimiento y permitir una mejor escalabilidad.

---

# Características

- Registro y administración de clientes
- Creación y consulta de facturas
- Gestión de transacciones
- Validación de datos con Pydantic
- Endpoints 

---

# Tecnologías Utilizadas

- Python 3
- FastAPI
- Pydantic
- Uvicorn

---

# Estructura del Proyecto

proyecto_fastapi/
│
├── app/
│   ├── api/
│   │   ├── clientes_router.py
│   │   ├── facturas_router.py
│   │   ├── transacciones_router.py
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   ├── clientes.py
│   │   ├── facturas.py
│   │   ├── transacciones.py
│   │   └── __init__.py
│   │
│   ├── repository.py
│   ├── main.py
│   └── __init__.py
│
├── requirements.txt
└── README.md


---

# Instalación

## 1. Clonar el repositorio

git clone (https://github.com/cdmd2009/python/tree/proyecto_fastapi)

## 2. Ingresar al proyecto

cd proyecto_fastapi


## 3. Crear un entorno virtual

python -m venv .venv

## 4. Activar el entorno virtual

.venv\Scripts\activate

## 5. Instalar dependencias

pip install -r requirements.txt

# Ejecución del Proyecto

Para iniciar el servidor de desarrollo:

uvicorn app.main:app --reload

La API estará disponible en:

http://127.0.0.1:8000


# Documentación Automática

FastAPI genera documentación interactiva automáticamente.

## Swagger UI

http://127.0.0.1:8000/docs

## ReDoc

http://127.0.0.1:8000/redoc


# Endpoints Disponibles

## Clientes

| Método | Endpoint       | Descripción                          |
| ------ | -------------- | ------------------------------------ |
| GET    | /clientes      | Obtener todos los clientes           |
| GET    | /clientes/{id} | Obtener un cliente por ID            |
| POST   | /clientes      | Registrar un cliente                 |
| PUT    | /clientes/{id} | Actualizar información de un cliente |
| DELETE | /clientes/{id} | Eliminar un cliente                  |



## Facturas

| Método | Endpoint  | Descripción                |
| ------ | --------- | -------------------------- |
| GET    | /facturas | Obtener todas las facturas |
| POST   | /facturas | Crear una factura          |

---

## Transacciones

| Método | Endpoint       | Descripción                     |
| ------ | -------------- | ------------------------------- |
| GET    | /transacciones | Obtener todas las transacciones |
| POST   | /transacciones | Registrar una transacción       |

---

# Ejemplo de Petición

## Crear Cliente

{
  "id": 1,
  "nombre": "Cristian Martinez",
  "correo": "cristian@example.com"
}
``

# Autor
Cristian Martinez


