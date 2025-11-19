from sqlmodel import SQLModel, Field, Relationship
from pydantic import BaseModel, field_validator
from typing import List, Optional
from datetime import datetime
import re


class AutoBase(SQLModel):
    marca: str = Field(min_length=1, max_length=100)
    modelo: str = Field(min_length=1, max_length=100)
    año: int = Field(ge=1900, le=datetime.now().year)
    numero_chasis: str = Field(min_length=1, max_length=50, unique=True)

    @field_validator('numero_chasis')
    @classmethod
    def validate_numero_chasis(cls, v):
        if not re.match(r'^[A-Za-z0-9]+$', v):
            raise ValueError('El número de chasis debe ser alfanumérico')
        return v

class VentaBase(SQLModel):
    nombre_comprador: str = Field(min_length=1, max_length=200)
    precio: float = Field(gt=0)
    auto_id: int = Field(foreign_key="auto.id")
    fecha_venta: datetime = Field(default_factory=datetime.now)

    @field_validator('fecha_venta')
    @classmethod
    def validate_fecha_venta(cls, v):
        if v > datetime.now():
            raise ValueError('La fecha de venta no puede ser futura')
        return v


class Venta(VentaBase, table=True):
    __tablename__ = "venta"

    id: Optional[int] = Field(default=None, primary_key=True)

    auto: "Auto" = Relationship(back_populates="ventas")

class Auto(AutoBase, table=True):
    __tablename__ = "auto"

    id: Optional[int] = Field(default=None, primary_key=True)

    ventas: List[Venta] = Relationship(back_populates="auto")


class AutoCreate(AutoBase):
    pass

class VentaCreate(VentaBase):
    pass


class AutoUpdate(SQLModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None
    año: Optional[int] = None

class VentaUpdate(SQLModel):
    nombre_comprador: Optional[str] = None
    precio: Optional[float] = None
    fecha_venta: Optional[datetime] = None


class AutoResponse(AutoBase):
    id: int

class VentaResponse(VentaBase):
    id: int

class AutoResponseWithVentas(AutoResponse):
    ventas: List[VentaResponse]

class VentaResponseWithAuto(VentaResponse):
    auto: AutoResponse