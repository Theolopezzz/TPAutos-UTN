from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List
from database import get_session
from models import Venta, VentaCreate, VentaUpdate, VentaResponse, VentaResponseWithAuto
from repository import VentaRepository

router = APIRouter(prefix="/ventas", tags=["ventas"])

@router.post("/", response_model=VentaResponse)
def create_venta(venta: VentaCreate, session: Session = Depends(get_session)):
    repo = VentaRepository()
    try:
        return repo.create(session, venta)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[VentaResponse])
def get_ventas(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    session: Session = Depends(get_session)
):
    repo = VentaRepository()
    return repo.get_all(session, skip=skip, limit=limit)

@router.get("/{venta_id}", response_model=VentaResponse)
def get_venta(venta_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository()
    venta = repo.get_by_id(session, venta_id)
    if not venta:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return venta

@router.put("/{venta_id}", response_model=VentaResponse)
def update_venta(venta_id: int, venta_update: VentaUpdate, session: Session = Depends(get_session)):
    repo = VentaRepository()
    venta = repo.update(session, venta_id, venta_update)
    if not venta:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return venta

@router.delete("/{venta_id}")
def delete_venta(venta_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository()
    success = repo.delete(session, venta_id)
    if not success:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    return {"message": "Venta eliminada"}

@router.get("/auto/{auto_id}", response_model=List[VentaResponse])
def get_ventas_by_auto(auto_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository()
    ventas = repo.get_by_auto_id(session, auto_id)
    return ventas

@router.get("/comprador/{nombre}", response_model=List[VentaResponse])
def get_ventas_by_comprador(nombre: str, session: Session = Depends(get_session)):
    repo = VentaRepository()
    ventas = repo.get_by_comprador(session, nombre)
    return ventas

@router.get("/{venta_id}/with-auto", response_model=VentaResponseWithAuto)
def get_venta_with_auto(venta_id: int, session: Session = Depends(get_session)):
    repo = VentaRepository()
    venta = repo.get_by_id(session, venta_id)
    if not venta:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    
    session.refresh(venta, attribute_names=["auto"])
    return VentaResponseWithAuto.from_orm(venta)