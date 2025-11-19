from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List
from database import get_session
from models import Auto, AutoCreate, AutoUpdate, AutoResponse, AutoResponseWithVentas
from repository import AutoRepository

router = APIRouter(prefix="/autos", tags=["autos"])

@router.post("/", response_model=AutoResponse)
def create_auto(auto: AutoCreate, session: Session = Depends(get_session)):
    repo = AutoRepository()
    
    existing_auto = repo.get_by_chasis(session, auto.numero_chasis)
    if existing_auto:
        raise HTTPException(status_code=400, detail="Ya existe un auto con este número de chasis")
    
    return repo.create(session, auto)

@router.get("/", response_model=List[AutoResponse])
def get_autos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    session: Session = Depends(get_session)
):
    repo = AutoRepository()
    return repo.get_all(session, skip=skip, limit=limit)

@router.get("/{auto_id}", response_model=AutoResponse)
def get_auto(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository()
    auto = repo.get_by_id(session, auto_id)
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    return auto

@router.put("/{auto_id}", response_model=AutoResponse)
def update_auto(auto_id: int, auto_update: AutoUpdate, session: Session = Depends(get_session)):
    repo = AutoRepository()
    auto = repo.update(session, auto_id, auto_update)
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    return auto

@router.delete("/{auto_id}")
def delete_auto(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository()
    success = repo.delete(session, auto_id)
    if not success:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    return {"message": "Auto eliminado"}

@router.get("/chasis/{numero_chasis}", response_model=AutoResponse)
def get_auto_by_chasis(numero_chasis: str, session: Session = Depends(get_session)):
    repo = AutoRepository()
    auto = repo.get_by_chasis(session, numero_chasis)
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    return auto

@router.get("/{auto_id}/with-ventas", response_model=AutoResponseWithVentas)
def get_auto_with_ventas(auto_id: int, session: Session = Depends(get_session)):
    repo = AutoRepository()
    auto = repo.get_by_id(session, auto_id)
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    
    session.refresh(auto, attribute_names=["ventas"])
    return AutoResponseWithVentas.from_orm(auto)