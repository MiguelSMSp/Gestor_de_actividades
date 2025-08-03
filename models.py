import db
from sqlalchemy import Column, Integer, String, Boolean, Date, DateTime



class Tarea(db.Base):
    __tablename__ ='tarea'
    id = Column(Integer, primary_key=True)
    contenido = Column(String(200), nullable=False)
    categoria = Column(String(200), nullable=False)
    fecha_limite = Column(DateTime)
    hecha = Column(Boolean)

    def __init__(self, contenido, hecha, categoria, fecha_limite):
        self.contenido = contenido
        self.hecha = hecha
        self.categoria = categoria
        self.fecha_limite = fecha_limite



    def __repr__(self):
        return "Tarea creada"



