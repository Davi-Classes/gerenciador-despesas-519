from typing import Optional
from datetime import date, datetime
from pydantic import BaseModel


class DespesaIn(BaseModel):
    nome: str
    valor: float
    descricao: Optional[str] = None
    data_pagamento: date


class DespesaOut(BaseModel):
    id: int
    nome: str
    valor: float
    descricao: Optional[str]
    data_pagamento: date
    data_criacao: datetime


class MessageOut(BaseModel):
    message: str
