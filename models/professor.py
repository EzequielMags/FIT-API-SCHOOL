from models import db 
from sqlalchemy import Column, Integer, String, ForeignKey,VARCHAR, TEXT
from sqlalchemy.orm import relationship 


class Professor(db.Model):
    __tablename__ = "professor"
    id = Column(Integer, primary_key=True)
    nome = Column(VARCHAR(100), nullable=False)
    idade = Column(Integer, nullable=False)
    materia = Column(VARCHAR(100), nullable=False)
    observacoes = Column(TEXT, nullable=True)