import sqlalchemy
from models import db 
from sqlalchemy import Column, Integer, String, ForeignKey,VARCHAR, DATE, FLOAT
from sqlalchemy.orm import relationship 

class Aluno(db.Model):
    __tablename__ = "aluno"
    id = Column(Integer, primary_key=True) ### COLOCAR db antes de cada coluna
    nome = Column(VARCHAR(100), nullable=False)
    idade = Column(Integer, nullable=False)
    turma_id = Column(Integer, ForeignKey("turma.id"), nullable=False)
    data_nascimento = Column(DATE, nullable=False)
    nota_primeiro_semestre = Column(FLOAT, nullable=False)
    nota_segundo_semestre = Column(FLOAT, nullable=False)
    media_final = Column(FLOAT, nullable=False)
    turma = relationship("Turma")