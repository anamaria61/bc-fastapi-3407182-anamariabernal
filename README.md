🍳 Cooking School API
¡Bienvenido a la API de gestión de la Academia Culinaria! Este proyecto es una API robusta construida con FastAPI que permite gestionar estudiantes, recetas, clases y chefs de manera eficiente.

🚀 Características
Gestión de Estudiantes: Consulta información detallada de alumnos por ID.

Recetario Digital: Acceso a recetas según su identificador único.

Control de Clases: Vinculación inteligente entre clases y chefs asignados.

Buscador de Chefs: Filtro especializado por área culinaria (Repostería, Coctelería, etc.) con soporte para mayúsculas/minúsculas.

Documentación Automática: Generación instantánea de docs interactivos.

🛠️ Tecnologías Utilizadas
Python 3.x

FastAPI (Framework principal)

Uvicorn (Servidor ASGI)

🏁 Instalación y Uso
Sigue estos pasos para ejecutar el proyecto en tu máquina local:

Clonar el repositorio:

Bash
git clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-repositorio
Crear y activar un entorno virtual:

Bash
python -m venv venv
source venv/Scripts/activate  # En Windows (Git Bash)
Instalar dependencias:

Bash
pip install fastapi uvicorn
Lanzar el servidor:

Bash
uvicorn main:app --reload
📖 Guía de Endpoints
Una vez encendido el servidor, puedes probar las siguientes rutas:

🏠 Base
GET /: Información general del estado de la academia.

👥 Estudiantes y Recetas
GET /students/{id}: Obtiene datos de un alumno específico.

GET /recipes/{id}: Consulta los detalles de una receta.

🏫 Clases (Lógica Relacional)
GET /classe/{id}: Retorna el nombre de la clase y busca automáticamente el nombre del chef encargado usando su ID.

👨‍🍳 Chefs (Buscador con Query Params)
GET /chefs/?specialty=nombre: Filtra la lista de chefs por su especialidad.

Ejemplo: /chefs/?specialty=repostería

🧪 Documentación Interactiva
La API cuenta con documentación autogenerada disponible en:

Swagger UI: http://127.0.0.1:8000/docs (Para probar los endpoints directamente).

ReDoc: http://127.0.0.1:8000/redoc (Vista de lectura limpia).
