from fastapi import FastAPI
#Instancia de FastAPI
app = FastAPI(
    title="Cooking School API",
    descrption="API de una escuela de cocina",
    version="1.0.0",
)

fake_students_db: list[dict] = [
    {"id": 1, "name": "Carlos", "level": "Principiante"},
    {"id": 2, "name": "Lucia", "level": "Avanzado"},
]

fake_recipes_db: list[dict] = [
    {"id": 1, "name": "Pollo a la Naranja", "difficulty": "Media"},
    {"id": 2, "name": "Lentejas", "difficulty": "Baja"},
]

fake_classes_db: list[dict] = [
    {"id": 1, "name": "Repostería Básica", "chef_id": 1},
    {"id": 2, "name": "Coctelería Media", "chef_id": 2},
]

fake_chefs_db: list[dict] = [
    {"id": 1, "name": "Pablo Gonzalez", "specialty": "Repostería"},
    {"id": 2, "name": "Lia Mendez", "specialty": "Coctelería"}
]

#Endpoint GET/
@app.get("/")
async def root()-> dict[str, str | list[str]]:
    return {
          "name": "Cooking School API",
          "version": "1.0.0",
          "status": "Open",
          "docs": "/docs",
    }

#Endpoint GET /students/{student_id}
@app.get("/students/{student_id}")
async def get_student(student_id: int):
    for student in fake_students_db:
        if student["id"] == student_id:
            return student
    return {"error": "Error, estudiante no encontrado"}

@app.get("/recipes/{recipe_id}")
async def get_recipe(recipe_id: int):
    for recipe in fake_recipes_db:
        if recipe["id"] == recipe_id:
            return recipe
    return {"error": "Error, receta no encontrada"}

@app.get("/classe/{class_id}")
async def get_class(class_id: int):
    classes = fake_classes_db
#Busco la clase por su id
    found_class = next((c for c in classes
                        if c["id"] == class_id), None)
    
    if not found_class:
        return {"error": "Error, clase no encontrada"}
    
# Aquí voy a extraer el id del chef de esta clase  
    id_chef_clase = found_class["chef_id"]
                                    
#Luego voy a buscar en la lista de chefs, a quien le pertenece ese id
    chefs = fake_chefs_db
    chef = next((ch for ch in chefs 
                 if ch["id"] == id_chef_clase), None)

#Retorno el nombre de laclase y el respectivo chef
    return {
            "clase": found_class["name"],
            "chef": chef["name"] if chef else "Chef no encontrado"
        }

#Query Parameter
@app.get("/chefs/")
async def search_chef(specialty: str):
    chefs = fake_chefs_db
    results = [chef for chef in chefs 
               if chef["specialty"] == specialty]
    if results: 
        return results
    return {"message": f"No hay chefs especialistas en: {specialty}"}
#.lower para aseguarar que la especialidad sea válida, si escriben en mayúsculas automáticamente se pasan a minúsculas, para evitar errores