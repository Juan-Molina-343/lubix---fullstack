from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import user_routers

# Crear la aplicación principal
app = FastAPI()

# Configuración de CORS
origins = [
    "http://localhost:5173",  # tu frontend en Vite
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],          # métodos permitidos (GET, POST, etc.)
    allow_headers=["*"],          # headers permitidos
)

# Registrar el router de usuarios
app.include_router(user_routers.router)