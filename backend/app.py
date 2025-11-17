from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.medicoRouter import router as medicoRouter
from routes.especialidadRouter import router as especialidadRouter
from routes.turnoRouter import router as turnoRouter
from routes.pacientesRouter import router as pacienteRouter

app = FastAPI(title="Sistema de Turnos Médicos")

# 👉 Registramos los routers con prefijo común /api
app.include_router(medicoRouter, prefix="/api")
app.include_router(especialidadRouter, prefix="/api")
app.include_router(turnoRouter, prefix="/api")
app.include_router(pacienteRouter, prefix="/api")

# CORS
origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API Sistema de Turnos Médicos funcionando 🚑"}
