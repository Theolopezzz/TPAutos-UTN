from fastapi import FastAPI
from database import create_tables
from autos import router as autos_router
from ventas import router as ventas_router

app = FastAPI(
    title="API CRUD de Ventas de Autos",
    description="API REST para gestionar autos y sus ventas",
    version="1.0.0"
)

app.include_router(autos_router)
app.include_router(ventas_router)

@app.on_event("startup")
def on_startup():
    create_tables()

@app.get("/")
def read_root():
    return {"message": "API CRUD de Ventas de Autos", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}