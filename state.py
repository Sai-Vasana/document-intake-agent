from pydantic import BaseModel
from typing import Optional

class AgentState(BaseModel):
    file_name: str
    file_path: str
    raw_text: Optional[str] = None
    document_type: Optional[str] = None
    summary: Optional[str] = None
    validation_errors: Optional[list] = []
    approved: Optional[bool] = False
