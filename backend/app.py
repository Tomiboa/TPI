from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.medicoRouter import router as medicoRouter
from routes.especialidadRouter import router as especialidadRouter
from routes.turnoRouter import router as turnoRouter

app = FastAPI(title="Sistema de Turnos Médicos")

app.include_router(medicoRouter, prefix="/api", tags=["medicos"])
app.include_router(especialidadRouter, prefix="/api", tags=["especialidades"])
app.include_router(turnoRouter, prefix="/api", tags=["turnos"])

origins = [
    "http://localhost:5173"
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
