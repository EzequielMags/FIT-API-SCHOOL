from models import db 
from sqlalchemy import Column, Integer, String, ForeignKey,VARCHAR, TEXT, Boolean
from sqlalchemy.orm import relationship 


class Turma(db.Model):
    __tablename__ = "turma"
    id = Column(Integer, primary_key=True)
    descricao = Column(VARCHAR(100), nullable=False)
    professor_id = Column(Integer, ForeignKey("professor.id"), nullable=False)
    ativo = Column(Boolean, nullable=False)
    professor = relationship("Professor")