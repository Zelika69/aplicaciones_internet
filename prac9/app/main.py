from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.security.auth import crear_token
from app.routers import libros
from app.data.db import engine
from app.data import usuario

usuario.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Usuario de prueba
    if form_data.username == "admin" and form_data.password == "admin123":
        token = crear_token({"sub": form_data.username})
        return {"access_token": token, "token_type": "bearer"}
    return {"error": "Credenciales incorrectas"}

app.include_router(libros.routerU)