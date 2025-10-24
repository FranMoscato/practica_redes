from fastapi import FastAPI,Form,UploadFile, File
from typing import Annotated
import os
import shutil
import json
from compras import * 

app = FastAPI()

context = Context(ConcreteStrategyNoDiscount())

@app.get("/")
async def prueba_root():
    return {"message": "Accediste al endpoint de prueba"}

@app.get("/files")
async def listar_archivo():
    os.makedirs("files", exist_ok=True)
    current_dir = os.getcwd()
    folder_path = os.path.join(current_dir, "files")

    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    return {"files": files}

@app.post("/files")
async def create_file(
    name: Annotated[str, Form(...)],      # nombre del archivo
    content: Annotated[str, Form(...)]    # contenido de texto
):
    os.makedirs("files", exist_ok=True)
    current_dir = os.getcwd()
    folder_path = os.path.join(current_dir, "files",name)
    with open(folder_path, "w", encoding="utf-8") as f:
        f.write(content)

    return {
        "saved_as": name,
        "size_bytes": len(content.encode("utf-8"))
    }

@app.get("/files/{file_name}")
async def contenido_archivo(name: str):
    os.makedirs("files", exist_ok=True)

    current_dir = os.getcwd()
    folder_path = os.path.join(current_dir, "files",name)

    # Verificar si el archivo existe
    if not os.path.exists(folder_path):
        return {"error": f"El archivo '{name}' no existe."}

    # Leer el contenido
    with open(folder_path, "r", encoding="utf-8") as f:
        content = f.read()

    return {
        "file name": name,
        "content": content
    }



@app.post("/files/{purchase}")
async def process_file(file: UploadFile = File(...)):

    # Carpeta para archivos subidos
    os.makedirs("files", exist_ok=True)
    current_dir = os.getcwd()
    uploaded_path = os.path.join(current_dir,"files", file.filename)

    # Guardar el archivo subido
    with open(uploaded_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Leer el JSON del archivo subido
    with open(uploaded_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if data['discount'] == 'student':
        context._strategy=ConcreteStrategyStudent()
    elif data['discount'] == 'BlackFriday':
        context._strategy=ConcreteStrategyBlackFriday()
    else:
        context._strategy=ConcreteStrategyNoDiscount()

    return context.do_some_business_logic(data['items'])

