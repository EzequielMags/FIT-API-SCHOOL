from models import db 
from sqlalchemy import Column, Integer, String, ForeignKey, VARCHAR, DATE, Float
from sqlalchemy.orm import relationship 
from datetime import date

class Aluno(db.Model):
    __tablename__ = "aluno"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(VARCHAR(100), nullable=False)
    idade = Column(Integer, nullable=False)
    turma_id = Column(Integer, ForeignKey("turma.id"), nullable=False)
    data_nascimento = Column(DATE, nullable=False)
    nota_primeiro_semestre = Column(Float, nullable=True)
    nota_segundo_semestre = Column(Float, nullable=True)
    media_final = Column(Float, nullable=True)
    
    # Relacionamento com Turma (muitos alunos pertencem a uma turma)
    turma = relationship("Turma", back_populates="alunos")
    
    def __repr__(self):
        return f'<Aluno {self.nome}>'
    
    def calcular_media_final(self):
        """Calcula a média final baseada nas notas dos dois semestres"""
        if self.nota_primeiro_semestre is not None and self.nota_segundo_semestre is not None:
            self.media_final = (self.nota_primeiro_semestre + self.nota_segundo_semestre) / 2
            return self.media_final
        return None
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'idade': self.idade,
            'turma_id': self.turma_id,
            'data_nascimento': self.data_nascimento.isoformat() if self.data_nascimento else None,
            'nota_primeiro_semestre': self.nota_primeiro_semestre,
            'nota_segundo_semestre': self.nota_segundo_semestre,
            'media_final': self.media_final,
            'turma': self.turma.to_dict() if self.turma else None
        }