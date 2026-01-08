from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)
    file_name = Column(String, unique=True)
    raw_text = Column(Text)
    document_type = Column(String)
    summary = Column(Text)
    validation_errors = Column(Text)
    approved = Column(Boolean, default=False)
