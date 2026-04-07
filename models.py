# models é o arquivo onde fica as classes
from sqlalchemy import create_engine, Column, Integer, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

base = declarative_base()

engine = create_engine("slite:///escola.db")

Session = sessionmaker(bind=engie)

#Tabelas Curso a Alunos (1:N)

class Curso(Base):
    __tablename__ = "cursos"

    id = Colum(Interger, primary_Key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    carga_horaria = Column(Integer, nullable=false)

    alunos = relationship("Aluno", back_populates=("curso"))

    def __repr__(self):
        return f"Curso = id: {self.id} - nome {self.nome} - carga Hóraria: {self.carga_roraria}"


class Aluno(Base):
    __tablename__ = "alunos"

    id = Colum(Interger, primary_Key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(Integer, unique=false)

    curso_id = Column(Integer, ForeignKey("cursos.id"))

    curso = relationship("Curso", back_populates="alunos")

    def __repr__(self):
        return f"Aluno = id: {self.id} - nome {self.nome} - email: {self.carga_roraria}"