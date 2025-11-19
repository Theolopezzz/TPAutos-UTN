from typing import List, Optional
from sqlmodel import Session, select
from models import Auto, Venta, AutoCreate, VentaCreate, AutoUpdate, VentaUpdate


class AutoRepository:
    def create(self, session: Session, auto_create: AutoCreate) -> Auto:
        auto = Auto(**auto_create.dict())
        session.add(auto)
        session.commit()
        session.refresh(auto)
        return auto

    def get_by_id(self, session: Session, auto_id: int) -> Optional[Auto]:
        return session.get(Auto, auto_id)

    def get_all(self, session: Session, skip: int = 0, limit: int = 100) -> List[Auto]:
        statement = select(Auto).offset(skip).limit(limit)
        results = session.exec(statement)
        return results.all()

    def update(self, session: Session, auto_id: int, auto_update: AutoUpdate) -> Optional[Auto]:
        auto = session.get(Auto, auto_id)
        if auto:
            for key, value in auto_update.dict(exclude_unset=True).items():
                setattr(auto, key, value)
            session.add(auto)
            session.commit()
            session.refresh(auto)
        return auto

    def delete(self, session: Session, auto_id: int) -> bool:
        auto = session.get(Auto, auto_id)
        if auto:
            session.delete(auto)
            session.commit()
            return True
        return False

    def get_by_chasis(self, session: Session, numero_chasis: str) -> Optional[Auto]:
        statement = select(Auto).where(Auto.numero_chasis == numero_chasis)
        results = session.exec(statement)
        return results.first()


class VentaRepository:
    def create(self, session: Session, venta_create: VentaCreate) -> Venta:
        auto = session.get(Auto, venta_create.auto_id)
        if not auto:
            raise ValueError("El auto no existe")
        
        venta = Venta(**venta_create.dict())
        session.add(venta)
        session.commit()
        session.refresh(venta)
        return venta

    def get_by_id(self, session: Session, venta_id: int) -> Optional[Venta]:
        return session.get(Venta, venta_id)

    def get_all(self, session: Session, skip: int = 0, limit: int = 100) -> List[Venta]:
        statement = select(Venta).offset(skip).limit(limit)
        results = session.exec(statement)
        return results.all()

    def update(self, session: Session, venta_id: int, venta_update: VentaUpdate) -> Optional[Venta]:
        venta = session.get(Venta, venta_id)
        if venta:
            for key, value in venta_update.dict(exclude_unset=True).items():
                setattr(venta, key, value)
            session.add(venta)
            session.commit()
            session.refresh(venta)
        return venta

    def delete(self, session: Session, venta_id: int) -> bool:
        venta = session.get(Venta, venta_id)
        if venta:
            session.delete(venta)
            session.commit()
            return True
        return False

    def get_by_auto_id(self, session: Session, auto_id: int) -> List[Venta]:
        statement = select(Venta).where(Venta.auto_id == auto_id)
        results = session.exec(statement)
        return results.all()

    def get_by_comprador(self, session: Session, nombre: str) -> List[Venta]:
        statement = select(Venta).where(Venta.nombre_comprador.contains(nombre))
        results = session.exec(statement)
        return results.all()