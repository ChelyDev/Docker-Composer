from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import os

#busca a URL do ambiente ou usa o padrão do compose
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user_admin:senha_forte@db:5432/db_produtos")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

#id, nome, preco
class Produto(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    preco = Column(Float)

#criar a tabela automaticamente 
Base.metadata.create_all(bind=engine)

app = FastAPI()

#dependência para abrir/fechar o banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#GET /health
@app.get("/health")
def health():
    return {"status": "ok"}

#POST /produtos
@app.post("/produtos")
def criar_produto(nome: str, preco: float, db: Session = Depends(get_db)):
    item = Produto(nome=nome, preco=preco)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

#GET /produtos
@app.get("/produtos")
def listar_produtos(db: Session = Depends(get_db)):
    return db.query(Produto).all()