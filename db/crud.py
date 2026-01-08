from db.database import SessionLocal
from db.models import Document

# -------------------------------
# CREATE or UPDATE (UPSERT)
# -------------------------------
def create_or_update_document(data: dict):
    db = SessionLocal()

    doc = db.query(Document).filter(
        Document.file_name == data["file_name"]
    ).first()

    if doc:
        for key, value in data.items():
            setattr(doc, key, value)
    else:
        doc = Document(**data)
        db.add(doc)

    db.commit()
    db.refresh(doc)
    db.close()
    return doc


# -------------------------------
# READ (FETCH BY FILE NAME)
# -------------------------------
def get_document_by_name(file_name: str):
    db = SessionLocal()
    doc = db.query(Document).filter(
        Document.file_name == file_name
    ).first()
    db.close()
    return doc


# -------------------------------
# READ ALL (OPTIONAL – DASHBOARD)
# -------------------------------
def get_all_documents():
    db = SessionLocal()
    docs = db.query(Document).all()
    db.close()
    return docs

def update_document_approval(file_name: str, approved: bool):
    db = SessionLocal()
    doc = db.query(Document).filter(
        Document.file_name == file_name
    ).first()

    if doc:
        doc.approved = approved
        db.commit()

    db.close()
