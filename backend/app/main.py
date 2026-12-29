from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import Document
from .schemas import DocumentCreate, DocumentDetail, DocumentSummary


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/documents", response_model=DocumentSummary, status_code=201)
def create_document(data: DocumentCreate, db: Session = Depends(get_db)):
    document = Document(title=data.title, content=data.content)
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


@app.get("/documents", response_model=list[DocumentSummary])
def list_documents(db: Session = Depends(get_db)):
    query = select(Document).order_by(Document.created_at.desc(), Document.id.desc())
    return db.scalars(query).all()


@app.get("/documents/{document_id}", response_model=DocumentDetail)
def get_document(document_id: int, db: Session = Depends(get_db)):
    document = db.get(Document, document_id)
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")
    return document
